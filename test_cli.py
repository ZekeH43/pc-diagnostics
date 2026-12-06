import subprocess
import sys
import unittest
from pathlib import Path
import json
import tempfile


SCRIPT = Path(__file__).resolve().parent / "main.py"


class TestCommandLine(unittest.TestCase):
    def test_zero_threshold_passes(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--minimum-gib", "0"],
            capture_output=True,
            text=True,
            timeout=10
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "PASS: At least 0 GiB of disk space is available.",
            result.stdout
        )

    def test_negative_threshold_is_rejected(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--minimum-gib", "-1"],
            capture_output=True,
            text=True,
            timeout=10
        )

        self.assertEqual(result.returncode, 2)
        self.assertIn(
            "--minimum-gib must be zero or greater",
            result.stderr
        )

    def test_json_report_is_created(self):
        with tempfile.TemporaryDirectory() as folder:
            report_path = Path(folder) / "report.json"

            result = subprocess.run(
                [
                    sys.executable, str(SCRIPT),
                    "--minimum-gib", "0",
                    "--output", str(report_path)
                ],
                capture_output=True,
                text=True,
                timeout=10
            )

            self.assertEqual(result.returncode, 0, result.stderr)

            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["minimum_disk_gib"], 0)
            self.assertGreaterEqual(report["free_disk_gib"], 0)
            self.assertEqual(
                report["disk_check"],
                "PASS: At least 0 GiB of disk space is available."
            )

    def test_existing_report_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            report_path = Path(folder) / "report.json"
            report_path.write_text("Keep this report", encoding="utf-8")

            result = subprocess.run(
                [
                    sys.executable, str(SCRIPT),
                    "--output", str(report_path)
                ],
                capture_output=True,
                text=True,
                timeout=10
            )

            self.assertEqual(result.returncode, 2)
            self.assertIn("Could not save report:", result.stderr)
            self.assertEqual(
                report_path.read_text(encoding="utf-8"),
                "Keep this report"
            )


if __name__ == "__main__":
    unittest.main()