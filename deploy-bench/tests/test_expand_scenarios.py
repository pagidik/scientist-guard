import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools import expand_scenarios as expand


class ExpansionTests(unittest.TestCase):
    def run_expansion(self, src, dst, seeds="1,2,3"):
        args = ["expand", "--input", str(src), "--output", str(dst), "--seeds", seeds]
        with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()) as out:
            expand.main()
        return out.getvalue()

    def test_pilot_matches_committed_expansion(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = expand.ROOT / "scenarios" / "minimal_pilot.csv"
            dst = Path(tmp) / "nested" / "expanded.csv"
            self.assertIn("wrote 36 scenarios", self.run_expansion(src, dst))
            self.assertEqual(dst.read_text(encoding="utf-8"),
                             src.with_name("minimal_pilot_3seed.csv").read_text(encoding="utf-8"))

    def test_in_place_repeated_seeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            src.write_bytes(b"scenario_id,seed\na,0\n")
            self.run_expansion(src, src, "2,1,2")
            self.assertEqual(src.read_bytes(), b"scenario_id,seed\r\na-S2,2\r\na-S1,1\r\na-S2,2\r\n")

    def test_late_invalid_row_does_not_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            original = b"scenario_id,seed\na,0\nb,1,extra\n"
            src.write_bytes(original)
            with self.assertRaises(ValueError):
                self.run_expansion(src, src)
            self.assertEqual(src.read_bytes(), original)
            self.assertEqual(list(src.parent.iterdir()), [src])
