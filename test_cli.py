import subprocess
import sys
import unittest
from pathlib import Path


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


if __name__ == "__main__":
    unittest.main()