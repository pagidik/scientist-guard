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

    def test_preserve_hard_link_and_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            src.write_bytes(b"scenario_id,seed\na,0\n")
            dst = src.with_name("alias.csv")
            dst.hardlink_to(src)
            src.chmod(0o640)
            mode = src.stat().st_mode
            self.run_expansion(src, dst, "7")
            self.assertTrue(src.samefile(dst))
            self.assertEqual(dst.stat().st_mode, mode)
            self.assertEqual(src.read_bytes(), b"scenario_id,seed\r\na-S7,7\r\n")

    def test_preserve_symbolic_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            src.write_bytes(b"scenario_id,seed\na,0\n")
            dst = src.with_name("alias.csv")
            try:
                dst.symlink_to(src)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(str(exc))
            self.run_expansion(src, dst, "3")
            self.assertTrue(dst.is_symlink())
            self.assertEqual(src.read_bytes(), b"scenario_id,seed\r\na-S3,3\r\n")

    def test_large_unicode_rows_survive_spill(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            row = 'a,0,"café,\n' + "x" * 50000 + '"\r\n'
            header = "scenario_id,seed,note\r\n"
            src.write_bytes((header + row).encode())
            self.run_expansion(src, src)
            expected = header + "".join(row.replace("a,0", f"a-S{i},{i}") for i in (1, 2, 3))
            self.assertEqual(src.read_bytes(), expected.encode())

    def test_output_open_failure_leaves_source_intact(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "input.csv"
            original = b"scenario_id,seed\na,0\n"
            src.write_bytes(original)
            with self.assertRaises(OSError):
                self.run_expansion(src, Path(tmp))
            self.assertEqual(src.read_bytes(), original)
