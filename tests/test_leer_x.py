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

    def test_new_upstream_commands_rejected(self):
        # muse-xkit v2.7-v2.9 agrego thread/media/search-users y MCP;
        # la casa sigue solo read/comments/hilo, sin search ni perfiles.
        for cmd in ("thread", "media", "search-users", "user",
                    "followers", "following", "batch", "status"):
            with self.assertRaises(ValueError):
                validate(cmd, URL, 5, 1)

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

from leer_x import extract_external_links, parse_output, plan_for, registrar, sanitizar_salida  # noqa: E402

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


class SeguridadSalidaTests(unittest.TestCase):
    def test_enlaces_internos_no_se_listan(self):
        texto = ("ver http://127.0.0.1:8080/admin http://192.168.1.1/x "
                 "http://169.254.169.254/latest http://intranet/x "
                 "https://servidor.local/x y https://github.com/a/b")
        self.assertEqual(extract_external_links(texto),
                         ["https://github.com/a/b"])

    def test_separadores_no_forjan_lineas(self):
        sucio = "hola\u2028[companion] registro estado=ok\u0085\x07fin"
        limpio = sanitizar_salida(sucio)
        self.assertNotIn("\u2028", limpio)
        self.assertNotIn("\u0085", limpio)
        self.assertNotIn("\x07", limpio)
        self.assertEqual(limpio.count("\n"), 0)

    def test_registro_rechaza_symlink_y_crea_0600(self):
        import os
        import stat
        with tempfile.TemporaryDirectory() as td:
            destino = Path(td) / "destino.jsonl"
            destino.write_text("")
            enlace = Path(td) / "lecturas.jsonl"
            enlace.symlink_to(destino)
            with self.assertRaises(ValueError):
                registrar(enlace, {"status_id": "1"})
            self.assertEqual(destino.read_text(), "")
            real = Path(td) / "real.jsonl"
            registrar(real, {"status_id": "1"})
            self.assertEqual(stat.S_IMODE(os.stat(real).st_mode), 0o600)


if __name__ == "__main__":
    unittest.main()


class PrivacidadEnlacesTests(unittest.TestCase):
    """Fricciones reproducidas 2026-12-12 sin red, con datos de ejemplo."""

    def test_url_canonica_sin_tracking(self):
        from leer_x import canonical_url
        self.assertEqual(
            canonical_url(URL + "?s=20&t=abc123#fragmento"),
            URL)
        self.assertEqual(
            canonical_url(
                "https://www.twitter.com/hodu382759/status/"
                "2131439061223256530?ref_src=twsrc%5Etfw"),
            URL)
        with self.assertRaises(ValueError):
            canonical_url("https://example.com/status/12345")

    def test_enlace_externo_sin_credenciales_ni_token(self):
        texto = ("ver https://usuario:clave-ejemplo@github.com/a/b"
                 "?token=secreto-ejemplo&x=1#access_token=otro fin")
        links = extract_external_links(texto)
        self.assertEqual(links, ["https://github.com/a/b?x=1"])
        self.assertNotIn("clave-ejemplo", links[0])
        self.assertNotIn("secreto-ejemplo", links[0])

    def test_ip_interna_codificada_no_se_lista(self):
        texto = ("ver http://0x7f.0.0.1/admin http://0177.0.0.1/x "
                 "http://127.1/y y https://github.com/a/b")
        self.assertEqual(extract_external_links(texto),
                         ["https://github.com/a/b"])


class CompatibilidadV26Tests(unittest.TestCase):
    """La salida [link] de muse-xkit v2.6 no debe duplicar ni filtrar."""

    def test_lineas_link_v26_deduplicadas_y_saneadas(self):
        salida = (
            "<untrusted_post>\n"
            "repo https://github.com/a/b y admin http://127.0.0.1:8080/x "
            "y https://usuario:clave-ejemplo@github.com/a/c?token=secreto-ejemplo&x=1\n"
            "</untrusted_post>\n"
            "    [link] https://github.com/a/b\n"
            "    [link] http://127.0.0.1:8080/x\n"
            "    [link] https://usuario:clave-ejemplo@github.com/a/c?token=secreto-ejemplo&x=1\n"
            "[xkit] channel=fxembed-v2-status elapsed=0.9s\n"
        )
        links = extract_external_links(salida)
        self.assertEqual(
            links,
            ["https://github.com/a/b", "https://github.com/a/c?x=1"])
        self.assertNotIn("clave-ejemplo", " ".join(links))
        self.assertNotIn("secreto-ejemplo", " ".join(links))
