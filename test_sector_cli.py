import subprocess
import sys
import unittest
from pathlib import Path


class TerminalTests(unittest.TestCase):
    def run_cli(self, data):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("sector.py"))],
            input=data, capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return result.stdout

    def test_input_ending_at_each_prompt(self):
        for data in ("", "1\n", "1\n10\n"):
            with self.subTest(data=data):
                output = self.run_cli(data)
                self.assertIn("Goodbye!", output)
                self.assertNotIn("Sector area =", output)

    def test_invalid_numbers_then_valid_calculation(self):
        output = self.run_cli("1\nnan\n-1\n10\n361\n90\n3\n")
        self.assertIn("Enter a positive number", output)
        self.assertIn("Enter an angle", output)
        self.assertIn("Sector area = 78.54 square units", output)

    def test_circle_share_and_signed_zero(self):
        for angle, share in [("-0", "0.00%"), ("0.001", "<0.01%"),
                             ("90", "25.00%"), ("359.999", ">99.99%"),
                             ("360", "100.00%")]:
            with self.subTest(angle=angle):
                output = self.run_cli(f"1\n10\n{angle}\n3\n")
                self.assertIn(f"Share of circle = {share}\n", output)
                if angle == "-0":
                    self.assertIn("Sector area = 0 square units", output)


if __name__ == "__main__":
    unittest.main()
