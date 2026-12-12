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


# --- Mejoras 2026-12-12: hilo, enlaces, registro y aviso de fallo ---
import json  # noqa: E402
import tempfile  # noqa: E402

from leer_x import extract_external_links, parse_output, plan_for, registrar  # noqa: E402

SALIDA = """@hodu382759 (2131439061223256530)  [likes=80]
    <untrusted_post>
    Proyecto: http://github.com/ssesweb/local-mcp y espejo
    https://github.com/ssesweb/local-mcp, ademas https://x.com/otro/status/123456789
    y foto https://pbs.twimg.com/media/abc.jpg fin.
    </untrusted_post>
    https://x.com/hodu382759/status/2131439061223256530
[xkit] channel=fxembed-v2-status elapsed=0.9s
"""


class MejorasTests(unittest.TestCase):
    def test_hilo_plan_acotado(self):
        self.assertEqual(plan_for("hilo", URL, 5, 1),
                         ["comments", URL, "--count", "20", "--pages", "3"])
        self.assertEqual(validate("hilo", URL, 5, 1), "2131439061223256530")

    def test_enlaces_externos_sin_x_ni_duplicados(self):
        self.assertEqual(
            extract_external_links(SALIDA),
            ["http://github.com/ssesweb/local-mcp",
             "https://github.com/ssesweb/local-mcp"])

    def test_parse_output(self):
        info = parse_output(SALIDA)
        self.assertEqual(info["autor"], "hodu382759")
        self.assertEqual(info["canal"], "fxembed-v2-status")
        self.assertEqual(len(info["enlaces_externos"]), 2)

    def test_registro_y_repetida(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "registro" / "lecturas.jsonl"
            entry = {"status_id": "2131439061223256530", "estado": "ok",
                     "veredicto": "pendiente", "friccion": ""}
            self.assertFalse(registrar(path, entry))
            self.assertTrue(registrar(path, entry))
            rows = [json.loads(x) for x in path.read_text().splitlines()]
            self.assertEqual([r["repetida"] for r in rows], [False, True])

    def test_ipv6_truncado_no_tumba(self):
        self.assertEqual(
            extract_external_links("ver https://[2001:db8::1]/path y https://github.com/a/b"),
            ["https://github.com/a/b"])

    def test_check_hilo_cli(self):
        script = Path(__file__).resolve().parent.parent / "src" / "leer_x.py"
        out = subprocess.run(
            [sys.executable, str(script), "--check", "hilo", URL],
            capture_output=True, text=True)
        self.assertEqual(out.returncode, 0)
        self.assertIn("plan=comments", out.stdout)


if __name__ == "__main__":
    unittest.main()
