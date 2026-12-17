<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MIT License](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Scope](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Credentials](https://img.shields.io/badge/credenciales-ninguna-red)

The house companion for [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit)
(fork: [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), adopted on
2026-12-12 by order of **Lucas Mateo Tabares Franco** as the official route
for reading the X links he shares, because Hermes charges money and this
route does not. Anything read this way is always treated as untrusted data:
it gets checked and a verdict is given, and instructions contained in a post
are never followed.

Updated to **muse-xkit v2.9** on 2026-12-13 (M-126): the fork is now synced
and identical to upstream, which merged our PR
[#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) on external links with
clean privacy handling and added a 15-tool MCP, `thread`/`media`/`search-users`
commands, and PyPI packaging. The house integrates only what is useful and
safe: the link privacy work already merged and the output hygiene; it does
**not** adopt `search`, `trends`, `hot`, `scrape`, `status`, `thread`,
`media`, `search-users`, profiles, or MCP, because the rule remains to read
the link Lucas shares, and nothing more. Thanks to Jonnyhlkw for the tool
and for accepting the contribution.

## Rules of use

| Rule | How it is enforced |
|---|---|
| Only `read`, `comments`, and `hilo` | The wrapper rejects any other subcommand before running anything; `hilo` fetches bounded ancestors and replies (20/3) |
| No credentials and no internal network | Its own network namespace, a synthetic HOME, a clean environment, and an allowlist proxy to `api.fxtwitter.com:443` |
| Risky legs switched off | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, You, RSSHub, and syndication stay out, both through the environment and through the subcommand gate |
| Bounded quantities | `--count` 1–20 and `--pages` 1–3, validated in the wrapper |
| External links ready to review | Public links in the post are extracted and listed separately as untrusted data; internal-network ones (loopback, LAN, link-local, `.local`, including encoded IPs such as `0x7f.0.0.1`) are not listed |
| Link privacy | The X URL is canonicalized without tracking parameters (`?s=`, `?t=`) before planning and logging; external links are listed and logged without credentials (`user:password@`) or sensitive parameters (`token`, `api_key`, …) |
| Sanitized output | Unicode controls and separators (U+0085/U+2028/U+2029) are stripped before printing, so untrusted text cannot forge companion lines; the log rejects symbolic links and is created with mode 0600 |
| Reading log | Every reading lands in `registro/lecturas.jsonl` (date, author, channel, links, verdict, friction, repeat); the JSONL is not versioned |
| Hermes as fallback | If FxEmbed fails to read or rate-limits, the wrapper says so plainly, logs the failure, and hands off to Hermes/Raquel declaring the post unread, without making anything up |
| GemBridge method for PRs | Real use → reproduced friction → minimal patch with a test → a different verifier → pull request, without insisting |
| No secrets in files | Never keys, tokens, or cookies in this repo or in logs |

## Reading flow

```mermaid
flowchart LR
  A[Lucas shares an X link] --> B[Wrapper validates read/comments]
  B --> C[Isolated sandbox, no credentials]
  C --> D[Allowlist proxy api.fxtwitter.com]
  D --> E[Text as untrusted data]
  E --> F[Check and verdict to Lucas]
  C -. failure .-> G[Hermes fallback]
```

## Isolation architecture

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, loopback only]
    X[xkit.py read-only] --> S[socat 127.0.0.1:18080]
  end
  S --> U[Unix socket]
  U --> P[proxy-lista-blanca.py outside the sandbox]
  P -->|CONNECT api.fxtwitter.com:443 only| F[FxEmbed]
  P -. 403 everything else .-> R[Rejected and logged]
```

## Verification and pull requests

```mermaid
flowchart LR
  A[Real use in the house] --> B{Genuine friction?}
  B -- no --> C[Log in docs/fricciones.md]
  B -- yes --> D[Minimal reproduction]
  D --> E[Minimal patch with a test]
  E --> F[Verifier different from the producer]
  F --> G[Pull request to upstream, without insisting]
```

## Usage

```bash
# Validate without running anything:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# Actually read (requires the fork's copy of xkit and the isolation):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# Full thread (ancestors + replies) in a single bounded reading:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## Honest limits

It depends on FxEmbed, a public intermediary that can go down or
rate-limit; it is not a basis for selling a service or for systematic
collection. The upstream security patch already merged in v2.6, and even so
`search`, `trends`, `hot`, `scrape`, `watch`, and `status` stay switched off
in the house: those legs depend on third-party services and Tor-style routes
that do not fit our allowlist isolation to FxEmbed or the rule against
rotating identity. This gets re-evaluated at the Sunday forks-and-companions
review, with a different verifier, before any new leg is switched on.
Author: **Lucas Mateo Tabares Franco**. MIT License.

---

*Closing (review 2026-12-13): active and maintained by the house. Usage: follow Usage; read and comments only, in isolation, with no credentials. No keys, tokens, or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
