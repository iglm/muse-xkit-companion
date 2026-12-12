#!/usr/bin/env python3
"""Envoltura oficial de la casa para leer enlaces de X con muse-xkit.

Solo permite los subcomandos ``read`` y ``comments`` con cantidades
acotadas, y delega la ejecucion al corredor aislado
``scripts/correr-aislado.sh``. Con ``--check`` valida y muestra el plan
sin ejecutar nada (lo que usan las pruebas).
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

URL_RE = re.compile(
    r"^https://(?:www\.)?(?:x\.com|twitter\.com)/[A-Za-z0-9_]{1,15}/status/(\d{5,25})(?:[/?#].*)?$"
)
ALLOWED = ("read", "comments")


def validate(command, url, count, pages):
    """Devuelve el ID de la publicacion o levanta ValueError."""
    if command not in ALLOWED:
        raise ValueError(
            f"subcomando no permitido: {command!r}; solo read y comments"
        )
    m = URL_RE.match(url.strip())
    if not m:
        raise ValueError(f"URL de X no valida: {url!r}")
    if not 1 <= count <= 20:
        raise ValueError("--count debe estar entre 1 y 20")
    if not 1 <= pages <= 3:
        raise ValueError("--pages debe estar entre 1 y 3")
    return m.group(1)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true",
                   help="validar y mostrar el plan sin ejecutar")
    p.add_argument("command", choices=list(ALLOWED) + ["search", "trends",
                   "hot", "scrape", "watch", "status"],
                   help="solo read y comments estan permitidos")
    p.add_argument("url")
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--pages", type=int, default=1)
    args = p.parse_args(argv)
    try:
        status_id = validate(args.command, args.url, args.count, args.pages)
    except ValueError as e:
        print(f"RECHAZADO: {e}", file=sys.stderr)
        return 2
    plan = [args.command, args.url]
    if args.command == "comments":
        plan += ["--count", str(args.count), "--pages", str(args.pages)]
    if args.check:
        print(f"OK status_id={status_id} plan={' '.join(plan)}")
        return 0
    xkit = os.environ.get("XKIT_PATH", "")
    if not xkit or not Path(xkit).is_file():
        print("RECHAZADO: define XKIT_PATH con la copia de xkit.py del fork",
              file=sys.stderr)
        return 2
    runner = Path(__file__).resolve().parent.parent / "scripts" / "correr-aislado.sh"
    return subprocess.run(["bash", str(runner), xkit, *plan]).returncode


if __name__ == "__main__":
    raise SystemExit(main())
