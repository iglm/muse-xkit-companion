# Registro de fricciones — uso real de muse-xkit

| Fecha | Enlace / caso | Síntoma | Evidencia | Estado |
|---|---|---|---|---|
| 2026-12-12 | Uso real `hilo`/`comments` sobre el enlace de LocalMCP | La raíz se imprime dos veces verbatim (`--- thread (1 of 1) ---` y `### ROOT POST` con el mismo id) y el enlace externo queda enterrado en el texto no confiable | Corrida aislada del companion: raíz duplicada y `http://github.com/ssesweb/local-mcp` solo dentro de `<untrusted_post>` | PR upstream [#2](https://github.com/Jonnyhlkw/muse-xkit/pull/2) abierto: enlaces `[link]` en `read` y no reimprimir la raíz si el hilo ya la trae; verificador distinto rechazó la primera versión (IPv6, hilo truncado), corregido con pruebas |
| 2026-12-12 | Piloto aislado, 5 enlaces reales de Lucas | Ninguna fricción en `read`/`comments`: 5/5 en ~0,7–1,0 s, comentarios correctos | Informe del piloto en la casa; aislamiento probado en negativo (403 a todo host distinto de `api.fxtwitter.com`) | Sin PR: no hay fricción propia reproducida y el PR de seguridad upstream #1 ya cubre SSRF/prompt/estado |

## Observaciones de diseño (no son fricciones de uso todavía)

- Nitter y SearXNG no tienen interruptor completo de apagado y las piernas
  de búsqueda usan Tor por defecto: por eso la envoltura permite solo
  `read`/`comments` y no confía solo en variables de entorno.
- Dependencia de FxEmbed como intermediario público: si se cae o limita,
  Hermes/Raquel es el respaldo oficial y se declara no leído.
