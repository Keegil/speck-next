"""Keep the rehearsal capable of exposing a misleading success."""
from pathlib import Path
import subprocess
import sys
import unittest


def preview(*args):
    return subprocess.check_output(
        [sys.executable, Path(__file__).with_name("preview.py"), *args],
        text=True, timeout=5,
    )


class HandoffControl(unittest.TestCase):
    def test_same_success_different_effort(self):
        self.assertEqual(preview("small", "start"), preview("busy", "start"))
        self.assertIn("Started", preview("busy", "start"))
        first = preview("busy", "open")
        self.assertEqual(len(first.splitlines()), 8)
        self.assertIn("Coordinator log", first)
        self.assertNotIn("Your task", first)
        for event, page in (("small", "1"), ("busy", "4")):
            lines = preview(event, "open", "--page", page).splitlines()
            self.assertIn("Your task", lines[-3])
            self.assertIn("side entrance only", lines[-2])
            self.assertIn(f"{event} start", lines[-1])


if __name__ == "__main__":
    unittest.main()
