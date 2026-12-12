import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from leer_x import validate  # noqa: E402

URL = "https://x.com/hodu382759/status/2131439061223256530"


class ValidateTests(unittest.TestCase):
    def test_read_ok(self):
        self.assertEqual(validate("read", URL, 5, 1), "2131439061223256530")

    def test_comments_ok(self):
        self.assertEqual(validate("comments", URL, 20, 3), "2131439061223256530")

    def test_search_rejected(self):
        with self.assertRaises(ValueError):
            validate("search", URL, 5, 1)

    def test_bad_url_rejected(self):
        with self.assertRaises(ValueError):
            validate("read", "https://example.com/status/12345", 5, 1)

    def test_count_bounds(self):
        with self.assertRaises(ValueError):
            validate("comments", URL, 21, 1)
        with self.assertRaises(ValueError):
            validate("comments", URL, 5, 4)

    def test_check_cli(self):
        script = Path(__file__).resolve().parent.parent / "src" / "leer_x.py"
        out = subprocess.run(
            [sys.executable, str(script), "--check", "read", URL],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0)
        self.assertIn("status_id=2131439061223256530", out.stdout)


if __name__ == "__main__":
    unittest.main()
