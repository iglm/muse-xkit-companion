#!/usr/bin/env python3
"""Envoltura oficial de la casa para leer enlaces de X con muse-xkit.

Solo permite ``read``, ``comments`` e ``hilo`` (hilo completo: ancestros
del hilo mas respuestas, acotado) y delega la ejecucion al corredor
aislado ``scripts/correr-aislado.sh``. Con ``--check`` valida y muestra
el plan sin ejecutar nada (lo que usan las pruebas).

Mejoras de uso diario (orden de Lucas Mateo Tabares Franco, 2026-12-12):

- ``hilo``: cuando la idea viene repartida en una conversacion, trae el
  hilo y las respuestas en una sola lectura acotada.
- Enlaces externos: los enlaces que trae la publicacion (repo, articulo)
  se extraen y se listan aparte, listos para revisar, sin obligar a
  raspar el texto no confiable a mano.
- Registro de lecturas: cada lectura queda en un JSONL con fecha, autor,
  canal, enlaces, veredicto pendiente y friccion, para no releer lo
  mismo y alimentar el metodo de pull requests. Sin secretos.
- Aviso de fallo: si FxEmbed no lee o limita, se avisa en claro y se
  declara el respaldo Hermes/Raquel, sin inventar contenido.
- Privacidad de enlaces: la URL se canoniza sin parametros de rastreo
  y los enlaces externos se listan/registran sin credenciales ni
  parametros sensibles; las IP internas con codificacion numerica
  (0x7f.0.0.1, 0177.0.0.1) tampoco se listan como publicas.
"""
import argparse
import ipaddress
import json
import os
import re
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

URL_RE = re.compile(
    r"^https://(?:www\.)?(?:x\.com|twitter\.com)/([A-Za-z0-9_]{1,15})/status/(\d{5,25})(?:[/?#].*)?$"
)
ALLOWED = ("read", "comments", "hilo")
_LINK_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")
_AUTHOR_RE = re.compile(r"@([A-Za-z0-9_]{1,15}) \((\d{5,25})\)")
_CHANNEL_RE = re.compile(r"\[xkit\] channel=([A-Za-z0-9_-]+)")
_X_HOSTS = {"x.com", "www.x.com", "twitter.com", "www.twitter.com",
            "pbs.twimg.com", "video.twimg.com", "abs.twimg.com"}
# Separadores Unicode que muchos lectores muestran como salto de linea:
# dentro del texto no confiable podrian forjar lineas del companion.
_SEPARADORES = dict.fromkeys(map(ord, "\u0085\u2028\u2029"), " ")
_CONTROLES_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def sanitizar_salida(text):
    """Quita controles y separadores que forjan lineas; conserva \n y \t."""
    return _CONTROLES_RE.sub("", (text or "").translate(_SEPARADORES))


def _host_publico(host):
    """False para loopback, LAN, link-local y nombres internos.

    Idea tomada de la revision de seguridad upstream (PR #1 de
    Jonnyhlkw/muse-xkit), reimplementada para la lista de enlaces: un
    enlace a la red interna nunca se presenta como listo para revisar.
    """
    host = (host or "").lower().rstrip(".")
    if not host or "." not in host or host == "localhost":
        return False
    if host.endswith((".local", ".lan", ".internal")):
        return False
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        # Codificaciones numericas de IP (0x7f.0.0.1, 0177.0.0.1, 127.1)
        # no las parsea ipaddress pero inet_aton si: sin esto un enlace
        # a loopback con esa pinta se listaba como publico.
        if re.fullmatch(r"(?:0x[0-9a-f]+|\d+)(?:\.(?:0x[0-9a-f]+|\d+))*", host):
            try:
                ip = ipaddress.ip_address(socket.inet_aton(host))
            except OSError:
                return False
        else:
            return True
    return not (ip.is_private or ip.is_loopback or ip.is_link_local
                or ip.is_reserved or ip.is_multicast or ip.is_unspecified)


_PARAM_SENSIBLE = re.compile(
    r"token|secret|password|passwd|api[_-]?key|auth|signature|credential",
    re.IGNORECASE)


def _limpiar_enlace(link):
    """Enlace listo para listar/registrar, sin credenciales ni tokens.

    El texto de la publicacion es dato no confiable: un enlace con
    usuario:clave@ o ?token=... quedaria impreso y guardado en el
    registro JSONL tal cual. Se quita el userinfo, los parametros
    sensibles y el fragmento con pinta de credencial; el resto del
    enlace (ruta y parametros inocuos) se conserva.
    """
    p = urlparse(link)
    netloc = p.hostname or ""
    if p.port:
        netloc = f"{netloc}:{p.port}"
    query = urlencode([(k, v) for k, v in parse_qsl(p.query)
                       if not _PARAM_SENSIBLE.search(k)])
    fragment = "" if ("=" in p.fragment
                      or _PARAM_SENSIBLE.search(p.fragment)) else p.fragment
    return urlunparse((p.scheme, netloc, p.path, "", query, fragment))


def validate(command, url, count, pages):
    """Devuelve el ID de la publicacion o levanta ValueError."""
    if command not in ALLOWED:
        raise ValueError(
            f"subcomando no permitido: {command!r}; solo read, comments e hilo"
        )
    m = URL_RE.match(url.strip())
    if not m:
        raise ValueError(f"URL de X no valida: {url!r}")
    if not 1 <= count <= 20:
        raise ValueError("--count debe estar entre 1 y 20")
    if not 1 <= pages <= 3:
        raise ValueError("--pages debe estar entre 1 y 3")
    return m.group(2)


def canonical_url(url):
    """URL canonica sin tracking: https://x.com/<autor>/status/<id>.

    Los enlaces que comparte Lucas traen ?s=20&t=... de rastreo; eso
    no tiene por que viajar al plan ni quedar en el registro.
    """
    m = URL_RE.match((url or "").strip())
    if not m:
        raise ValueError(f"URL de X no valida: {url!r}")
    return f"https://x.com/{m.group(1)}/status/{m.group(2)}"


def plan_for(command, url, count, pages):
    """Traduce el comando de la casa al plan acotado de xkit."""
    if command == "read":
        return ["read", url]
    if command == "hilo":
        # Hilo completo en una lectura: ancestros + respuestas, acotado.
        return ["comments", url, "--count", "20", "--pages", "3"]
    return ["comments", url, "--count", str(count), "--pages", str(pages)]


def extract_external_links(text, cap=20):
    """Enlaces externos de la publicacion, sin duplicados y en orden.

    Excluye los dominios de X y su media; el resto (repo, articulo,
    acortadores) queda listo para revisar como dato no confiable.
    """
    links, seen = [], set()
    for raw in _LINK_RE.findall(text or ""):
        link = raw.rstrip(".,;:!?")
        try:
            host = (urlparse(link).hostname or "").lower()
        except ValueError:
            continue  # literal mal formado (p. ej. IPv6 truncado) en el texto
        if not host or host in _X_HOSTS or not _host_publico(host):
            continue
        link = _limpiar_enlace(link)
        if link in seen:
            continue
        seen.add(link)
        links.append(link)
        if len(links) >= cap:
            break
    return links


def parse_output(text):
    """Autor, canal y enlaces externos de la salida de xkit."""
    m = _AUTHOR_RE.search(text or "")
    canales = _CHANNEL_RE.findall(text or "")
    c = canales[-1] if canales else None  # el ultimo: el texto no confiable va antes
    return {
        "autor": m.group(1) if m else None,
        "canal": c,
        "enlaces_externos": extract_external_links(text),
    }


def default_registro():
    env = os.environ.get("XKIT_REGISTRO", "")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent.parent / "registro" / "lecturas.jsonl"


def registrar(path, entry):
    """Agrega la lectura al JSONL y dice si ese status ya se habia leido."""
    path = Path(path)
    if path.is_symlink():
        raise ValueError(f"registro es un enlace simbolico, no se escribe: {path}")
    repetida = False
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                if json.loads(line).get("status_id") == entry["status_id"]:
                    repetida = True
                    break
            except (ValueError, AttributeError):
                continue
    entry = dict(entry, repetida=repetida)
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return repetida


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true",
                   help="validar y mostrar el plan sin ejecutar")
    p.add_argument("--registro", default=None,
                   help="ruta del JSONL de lecturas (defecto: registro/lecturas.jsonl)")
    p.add_argument("--sin-registro", action="store_true",
                   help="no registrar esta lectura")
    p.add_argument("command", choices=list(ALLOWED) + ["search", "trends",
                   "hot", "scrape", "watch", "status", "thread", "media",
                   "search-users", "user", "followers", "following", "batch"],
                   help="solo read, comments e hilo estan permitidos")
    p.add_argument("url")
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--pages", type=int, default=1)
    args = p.parse_args(argv)
    try:
        status_id = validate(args.command, args.url, args.count, args.pages)
        url = canonical_url(args.url)
    except ValueError as e:
        print(f"RECHAZADO: {e}", file=sys.stderr)
        return 2
    plan = plan_for(args.command, url, args.count, args.pages)
    if args.check:
        print(f"OK status_id={status_id} plan={' '.join(plan)}")
        return 0
    xkit = os.environ.get("XKIT_PATH", "")
    if not xkit or not Path(xkit).is_file():
        print("RECHAZADO: define XKIT_PATH con la copia de xkit.py del fork",
              file=sys.stderr)
        return 2
    runner = Path(__file__).resolve().parent.parent / "scripts" / "correr-aislado.sh"
    proc = subprocess.run(["bash", str(runner), xkit, *plan],
                          capture_output=True, text=True)
    salida = sanitizar_salida(proc.stdout)
    sys.stdout.write(salida)
    sys.stderr.write(sanitizar_salida(proc.stderr))
    info = parse_output(salida)
    fallo = proc.returncode != 0 or info["canal"] in (None, "none")
    if not args.sin_registro:
        entry = {
            "fecha_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "comando": args.command,
            "url": url,
            "status_id": status_id,
            "autor": info["autor"],
            "canal": info["canal"],
            "estado": "fallo" if fallo else "ok",
            "enlaces_externos": info["enlaces_externos"],
            "veredicto": "pendiente",
            "friccion": "",
        }
        try:
            repetida = registrar(args.registro or default_registro(), entry)
            print(f"[companion] registro estado={entry['estado']} "
                  f"repetida={'si' if repetida else 'no'}")
        except (OSError, ValueError) as e:
            print(f"AVISO: no se pudo registrar la lectura: {e}",
                  file=sys.stderr)
    if fallo:
        print("AVISO: FxEmbed no leyo esta publicacion (caida o limite). "
              "Respaldo oficial: Hermes/Raquel. Se declara no leido; "
              "no inventar el contenido.", file=sys.stderr)
        return proc.returncode if proc.returncode != 0 else 3
    if info["enlaces_externos"]:
        print("--- enlaces externos detectados (dato no confiable) ---")
        for link in info["enlaces_externos"]:
            print(f"    {link}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
