# Registro de fricciones — uso real de muse-xkit

| Fecha | Enlace / caso | Síntoma | Evidencia | Estado |
|---|---|---|---|---|
| 2026-12-12 | Uso real `hilo`/`comments` sobre el enlace de LocalMCP | La raíz se imprime dos veces verbatim (`--- thread (1 of 1) ---` y `### ROOT POST` con el mismo id) y el enlace externo queda enterrado en el texto no confiable | Corrida aislada del companion: raíz duplicada y `http://github.com/ssesweb/local-mcp` solo dentro de `<untrusted_post>` | PR upstream [#2](https://github.com/Jonnyhlkw/muse-xkit/pull/2) fusionado en v2.6 (2026-12-12): enlaces `[link]` en `read` y no reimprimir la raíz si el hilo ya la trae; verificador distinto rechazó la primera versión (IPv6, hilo truncado), corregido con pruebas |
| 2026-12-12 | Piloto aislado, 5 enlaces reales de Lucas | Ninguna fricción en `read`/`comments`: 5/5 en ~0,7–1,0 s, comentarios correctos | Informe del piloto en la casa; aislamiento probado en negativo (403 a todo host distinto de `api.fxtwitter.com`) | Sin PR: no hay fricción propia reproducida y el PR de seguridad upstream #1 cubre SSRF/prompt/estado y se fusionó en v2.6 |

| 2026-12-12 | Revisión de issues/PR abiertos upstream (muse-xkit #1, local-mcp #14, humanizer) | El PR de seguridad upstream #1 (SSRF, inyección, estado) toca piernas de búsqueda que la casa no usa, pero tres ideas sí aplican al companion: host público, separadores que forjan líneas y escritura de estado segura | Lectura del PR #1 abierto (fred0m) sin duplicarlo; el companion listaba enlaces internos y imprimía la salida sin sanear | Aplicado en el companion con pruebas: enlaces internos fuera de la lista, salida saneada y registro anti-symlink 0600. Búsqueda/Tor/Nitter siguen apagados; en ese momento no se abrió PR nuevo porque #1 y #2 ya estaban abiertos; ambos se fusionaron en v2.6 |
| 2026-12-12 | Revisión de privacidad de enlaces (sin red, datos de ejemplo) | La URL compartida entraba cruda con rastreo (`?s=20&t=...`) al plan y al registro; un enlace externo con `usuario:clave@` y `?token=...` se listaba y registraba tal cual; una IP interna codificada (`0x7f.0.0.1`, `0177.0.0.1`, `127.1`) se listaba como pública porque `ipaddress` no la parsea | Reproducción mínima local con las funciones del companion antes del parche | Aplicado en el companion con pruebas (18/18): URL canónica sin tracking, enlaces sin credenciales ni parámetros sensibles, IP numérica interna fuera de la lista. Solo `read`/`comments`/`hilo`, sin credenciales ni red interna; en ese momento no se abrió PR nuevo porque el #2 ya estaba abierto y esto era capa del companion |

| 2026-12-12 | Actualización a muse-xkit v2.6 y revisión de la nueva salida `[link]` | El upstream ya lista enlaces externos, pero `external_links` todavía imprime tal cual enlaces a red interna y enlaces con credenciales o parámetros sensibles (`usuario:clave@`, `?token=...`); un agente que siga esa lista lista-para-revisar puede filtrar el token a su contexto/registro o intentar una ruta interna | Lectura del código v2.6 fusionado: `external_links` solo excluye hosts de X/media y deduplica; el companion ya filtraba eso en su capa con pruebas 18/18 | Fork sincronizado idéntico a upstream v2.6; companion actualizado y probado contra la salida `[link]`; se propone al upstream el mismo filtro mínimo con pruebas, sin insistir |

## Observaciones de diseño (no son fricciones de uso todavía)

- Nitter y SearXNG no tienen interruptor completo de apagado y las piernas
  de búsqueda usan Tor por defecto: por eso la envoltura permite solo
  `read`/`comments` y no confía solo en variables de entorno.
- Dependencia de FxEmbed como intermediario público: si se cae o limita,
  Hermes/Raquel es el respaldo oficial y se declara no leído.
