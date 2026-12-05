import unittest
from main import check_disk_space


class TestDiskSpace(unittest.TestCase):
    def test_belowthreshold(self):
        result = check_disk_space(9)
        self.assertEqual(
            result,
            "WARNING: Less than 10 GiB of disk space is available."
        )

    def test_exactly_at_threshold(self):
        result = check_disk_space(10)
        self.assertEqual(
            result,
            "PASS: At least 10 GiB of disk space is available."
        )

    def test_above_threshold(self):
        result = check_disk_space(11)
        self.assertEqual(
            result,
            "PASS: At least 10 GiB of disk space is available."
        )

    def test_just_below_threshold(self):
        result = check_disk_space(9.99)
        self.assertEqual(
            result,
            "WARNING: Less than 10 GiB of disk space is available."
        )

    def test_just_above_threshold(self):
        result = check_disk_space(10.01)
        self.assertEqual(
            result, 
            "PASS: At least 10 GiB of disk space is available."
        )

    def test_custom_threshold(self):
        result = check_disk_space(15, 20)
        self.assertEqual(
            result,
            "WARNING: Less than 20 GiB of disk space is available."
        )


if __name__ == "__main__":
    unittest.main()