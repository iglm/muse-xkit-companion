#!/bin/bash
# Corredor aislado oficial: unshare user+net (solo loopback, sin ruta a la
# red interna ni a internet) + socat -> socket Unix -> proxy de lista blanca
# fuera del sandbox (solo api.fxtwitter.com:443; las credenciales del proxy
# de salida de la casa viven solo en ese proceso) + bwrap sin HOME real ni
# credenciales. Uso: correr-aislado.sh /ruta/xkit.py read|comments URL [...]
set -u
XKIT="${1:?falta ruta a xkit.py}"; shift
case "${1:-}" in
  read|comments) ;;
  *) echo "RECHAZADO: solo read y comments" >&2; exit 2 ;;
esac
BASE="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d /tmp/xkit-companion.XXXXXX)"
mkdir -p "$TMP/home" "$TMP/sock"
cleanup() { kill "${SHIM_PID:-}" 2>/dev/null; rm -rf "$TMP"; }
trap cleanup EXIT
python3 "$BASE/scripts/proxy-lista-blanca.py" "$TMP/proxy.log" "$TMP/sock/proxy.sock" &
SHIM_PID=$!
sleep 1
kill -0 "$SHIM_PID" 2>/dev/null || { echo "proxy no arranco" >&2; exit 12; }
cat > "$TMP/interior.sh" <<EOS
#!/bin/bash
set -u
ip link set lo up
socat TCP-LISTEN:18080,fork,reuseaddr,bind=127.0.0.1 UNIX-CONNECT:$TMP/sock/proxy.sock &
SOCAT_PID=\$!
sleep 0.5
bwrap \
  --die-with-parent --new-session \
  --unshare-pid --unshare-ipc --unshare-uts \
  --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind /lib64 /lib64 \
  --ro-bind /etc/ssl /etc/ssl \
  --tmpfs /proc --dev /dev --tmpfs /tmp \
  --bind $TMP/home /home/lector \
  --ro-bind "$XKIT" /work/xkit.py \
  --chdir /work --clearenv \
  --setenv PATH /usr/bin:/bin --setenv HOME /home/lector \
  --setenv LANG C.UTF-8 \
  --setenv HTTPS_PROXY http://127.0.0.1:18080 \
  --setenv HTTP_PROXY http://127.0.0.1:18080 \
  --setenv https_proxy http://127.0.0.1:18080 \
  --setenv http_proxy http://127.0.0.1:18080 \
  --setenv NO_PROXY "" --setenv no_proxy "" \
  --setenv XKIT_TOR_PROXY "" --setenv XKIT_SYNDICATION_CMD "" \
  --setenv XKIT_WEIR_CMD "" --setenv XKIT_RSSHUB_URL "" \
  --setenv XKIT_SEARXNG_URL "" --setenv XKIT_SEARXNG_AUTOSTART 0 \
  --setenv XKIT_NITTER_HOSTS "" --setenv XKIT_NITTER_REFRESH 0 \
  --setenv XKIT_EXA 0 --setenv XKIT_DDG 0 --setenv XKIT_STARTPAGE 0 \
  --setenv XKIT_TAVILY 0 --setenv XKIT_YOU 0 --setenv XKIT_FXSTATS 0 \
  --setenv XKIT_TRENDS24_DISABLE 1 \
  --setenv XKIT_STATE /tmp/xkit_state.json \
  --setenv PYTHONNOUSERSITE 1 \
  /usr/bin/python3 -I /work/xkit.py "\$@"
RC=\$?
kill \$SOCAT_PID 2>/dev/null
exit \$RC
EOS
chmod +x "$TMP/interior.sh"
timeout 100 unshare -Urn "$TMP/interior.sh" "$@"
