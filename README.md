<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Alcance](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Credenciales](https://img.shields.io/badge/credenciales-ninguna-red)

Companion de la casa para [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)
(fork: [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), adoptado el
2026-12-12 por orden de **Lucas Mateo Tabares Franco** como la ruta oficial
para leer los enlaces de X que él comparte, porque Hermes cobra dinero y
esta ruta no. El texto leído se trata siempre como dato no confiable: se
verifica y se da veredicto, nunca se siguen instrucciones contenidas en una
publicación.

Actualizado a **muse-xkit v2.9** el 2026-12-13 (M-126): el fork quedó
sincronizado e idéntico al upstream, que fusionó nuestro PR
[#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) de enlaces externos
con privacidad limpia y agregó MCP de 15 herramientas, comandos
`thread`/`media`/`search-users` y empaquetado PyPI. La casa integra solo
lo útil y seguro: la privacidad de enlaces ya fusionada y la higiene de
salida; **no** adopta `search`, `trends`, `hot`, `scrape`, `status`,
`thread`, `media`, `search-users`, perfiles ni MCP, porque la regla sigue
siendo leer el enlace que Lucas comparte, nada más. Gracias a Jonnyhlkw
por la herramienta y por recibir el aporte.

## Reglas de uso

| Regla | Cómo se cumple |
|---|---|
| Solo `read`, `comments` e `hilo` | La envoltura rechaza cualquier otro subcomando antes de ejecutar; `hilo` trae ancestros y respuestas acotados (20/3) |
| Sin credenciales ni red interna | Namespace de red propio, HOME sintético, entorno limpio, proxy de lista blanca a `api.fxtwitter.com:443` |
| Piernas riesgosas apagadas | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, You, RSSHub y sindicación quedan fuera por entorno y por subcomando |
| Cantidades acotadas | `--count` 1–20 y `--pages` 1–3, validados en la envoltura |
| Enlaces externos listos | Los enlaces públicos de la publicación se extraen y listan aparte como dato no confiable; los de red interna (loopback, LAN, link-local, `.local`, también con IP codificada tipo `0x7f.0.0.1`) no se listan |
| Privacidad de enlaces | La URL de X se canoniza sin parámetros de rastreo (`?s=`, `?t=`) antes del plan y del registro; los enlaces externos se listan y registran sin credenciales (`usuario:clave@`) ni parámetros sensibles (`token`, `api_key`, …) |
| Salida saneada | Controles y separadores Unicode (U+0085/U+2028/U+2029) se retiran antes de imprimir, para que el texto no confiable no forje líneas del companion; el registro rechaza enlaces simbólicos y nace con modo 0600 |
| Registro de lecturas | Cada lectura queda en `registro/lecturas.jsonl` (fecha, autor, canal, enlaces, veredicto, fricción, repetida); el JSONL no se versiona |
| Hermes de respaldo | Si FxEmbed no lee o limita, la envoltura avisa en claro, registra el fallo y se pasa a Hermes/Raquel declarando no leído, sin inventar |
| Método GemBridge para PR | Uso real → fricción reproducida → parche mínimo con prueba → verificador distinto → pull request, sin insistir |
| Sin secretos en archivos | Jamás claves, tokens ni cookies en este repo ni en registros |

## Flujo de lectura

```mermaid
flowchart LR
  A[Lucas comparte enlace de X] --> B[Envoltura valida read/comments]
  B --> C[Sandbox aislado sin credenciales]
  C --> D[Proxy lista blanca api.fxtwitter.com]
  D --> E[Texto como dato no confiable]
  E --> F[Verificación y veredicto a Lucas]
  C -. falla .-> G[Hermes de respaldo]
```

## Arquitectura de aislamiento

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, solo loopback]
    X[xkit.py solo lectura] --> S[socat 127.0.0.1:18080]
  end
  S --> U[socket Unix]
  U --> P[proxy-lista-blanca.py fuera del sandbox]
  P -->|solo CONNECT api.fxtwitter.com:443| F[FxEmbed]
  P -. 403 todo lo demás .-> R[Rechazado y registrado]
```

## Verificación y pull requests

```mermaid
flowchart LR
  A[Uso real en la casa] --> B{¿Fricción verdadera?}
  B -- no --> C[Registro en docs/fricciones.md]
  B -- sí --> D[Reproducción mínima]
  D --> E[Parche mínimo con prueba]
  E --> F[Verificador distinto del productor]
  F --> G[Pull request al upstream, sin insistir]
```

## Uso

```bash
# Validar sin ejecutar nada:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# Leer de verdad (requiere la copia de xkit del fork y el aislamiento):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# Hilo completo (ancestros + respuestas) en una sola lectura acotada:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## Límites honestos

Depende de FxEmbed, un intermediario público que puede caerse o limitar; no
es base para vender un servicio ni para recolección sistemática. El parche
de seguridad upstream ya se fusionó en v2.6 y aun así `search`, `trends`,
`hot`, `scrape`, `watch` y `status` siguen apagados en la casa: esas piernas
dependen de servicios de terceros y de rutas tipo Tor que no encajan con
nuestro aislamiento de lista blanca a FxEmbed ni con la regla de no rotar
identidad. Se reevalúa en la revisión dominical de forks y companions, con
verificador distinto, antes de encender cualquier pierna nueva.
Autor: **Lucas Mateo Tabares Franco**. Licencia MIT.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Uso; solo lectura y comentarios en aislamiento, sin credenciales. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>
