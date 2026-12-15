import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EXPECTED = "Sorry, I was ready at 8:55, laptop open, coffee in hand — then spent 9:00 admiring the Join button."
BANNED = ["alarm", "traffic", "overslept", "oversleep", "phone died", "snooze"]


def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "entry.txt"
        result = subprocess.run(
            [sys.executable, "main.py", str(out)],
            capture_output=True, text=True, timeout=10,
        )
        assert result.returncode == 0, result.stderr
        return out.read_text(encoding="utf-8")


class TestEntry(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(run_entry().strip(), EXPECTED)

    def test_gate_1_to_120_chars_one_line(self):
        text = run_entry().strip()
        self.assertTrue(1 <= len(text) <= 120)
        self.assertNotIn("\n", text)
        self.assertTrue(text.strip())

    def test_no_worn_standards(self):
        low = EXPECTED.lower()
        for word in BANNED:
            self.assertNotIn(word, low)

    def test_final_punch_and_scene(self):
        self.assertTrue(EXPECTED.endswith("Join button."))
        self.assertIn("8:55", EXPECTED)
        self.assertIn("9:00", EXPECTED)
        self.assertIn("laptop open", EXPECTED)
        self.assertIn("coffee in hand", EXPECTED)


if __name__ == "__main__":
    unittest.main()
