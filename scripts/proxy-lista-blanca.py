#!/usr/bin/env python3
"""CONNECT proxy de lista blanca del companion muse-xkit.

Escucha en un socket Unix local. Acepta CONNECT unicamente a
api.fxtwitter.com:443 y lo reenvia por el proxy de salida de la casa,
cuyas credenciales viven solo en este proceso (nunca en el sandbox).
Todo lo demas se rechaza y se registra.
"""
import base64
import os
import socket
import sys
import threading
import urllib.parse

ALLOW = {("api.fxtwitter.com", 443)}
SOCK_PATH = sys.argv[2] if len(sys.argv) > 2 else "/tmp/xkit-piloto/proxy.sock"
LOG = sys.argv[1] if len(sys.argv) > 1 else "/tmp/xkit-piloto/proxy.log"


def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def relay(a, b):
    try:
        while True:
            data = a.recv(65536)
            if not data:
                break
            b.sendall(data)
    except OSError:
        pass
    finally:
        try:
            b.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def handle(client):
    try:
        client.settimeout(20)
        buf = b""
        while b"\r\n\r\n" not in buf and len(buf) < 16384:
            chunk = client.recv(4096)
            if not chunk:
                return
            buf += chunk
        line = buf.split(b"\r\n", 1)[0].decode("latin1")
        parts = line.split(" ")
        if len(parts) < 2 or parts[0] != "CONNECT":
            log(f"REJECT non-CONNECT {line[:120]!r}")
            client.sendall(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
            return
        host, _, port_s = parts[1].rpartition(":")
        try:
            port = int(port_s)
        except ValueError:
            port = -1
        if (host.lower(), port) not in ALLOW:
            log(f"REJECT CONNECT {host}:{port}")
            client.sendall(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
            return
        upstream_url = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
        u = urllib.parse.urlparse(upstream_url)
        if not u.hostname or not u.port:
            log("ERROR no upstream proxy configured")
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n")
            return
        up = socket.create_connection((u.hostname, u.port), timeout=20)
        req = f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n"
        if u.username:
            cred = f"{urllib.parse.unquote(u.username)}:{urllib.parse.unquote(u.password or '')}"
            req += "Proxy-Authorization: Basic " + base64.b64encode(cred.encode()).decode() + "\r\n"
        req += "\r\n"
        up.sendall(req.encode())
        resp = b""
        while b"\r\n\r\n" not in resp and len(resp) < 16384:
            chunk = up.recv(4096)
            if not chunk:
                break
            resp += chunk
        status = resp.split(b"\r\n", 1)[0].decode("latin1", "replace")
        log(f"ALLOW CONNECT {host}:{port} upstream={status}")
        if b" 200" not in resp.split(b"\r\n", 1)[0]:
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n")
            up.close()
            return
        client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        rest = buf.split(b"\r\n\r\n", 1)[1]
        if rest:
            up.sendall(rest)
        up_rest = resp.split(b"\r\n\r\n", 1)[1] if b"\r\n\r\n" in resp else b""
        if up_rest:
            client.sendall(up_rest)
        client.settimeout(None)
        up.settimeout(None)
        t = threading.Thread(target=relay, args=(client, up), daemon=True)
        t.start()
        relay(up, client)
    except Exception as e:  # noqa: BLE001 - registrar y cerrar
        log(f"ERROR {type(e).__name__}: {e}")
    finally:
        try:
            client.close()
        except OSError:
            pass


def main():
    try:
        os.unlink(SOCK_PATH)
    except FileNotFoundError:
        pass
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(SOCK_PATH)
    os.chmod(SOCK_PATH, 0o777)
    srv.listen(32)
    log(f"LISTEN unix:{SOCK_PATH} allow={sorted(ALLOW)}")
    while True:
        client, _addr = srv.accept()
        threading.Thread(target=handle, args=(client,), daemon=True).start()


if __name__ == "__main__":
    main()
