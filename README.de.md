<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MIT Lizenz](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Anwendungsbereich](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Anmeldeinformationen](https://img.shields.io/badge/credenciales-ninguna-red)

Das Haus companion für [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (Gabelung): [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), angenommen auf 2026-12-12 im Auftrag von **Lucas Mateo Tabares Franco** Als offizielle Route zum Lesen der X-Links teilt er sich, weil Hermes Geld berechnet und diese Route nicht. Alles, was auf diese Weise gelesen wird, wird immer als nicht vertrauenswürdige Daten behandelt: Es wird überprüft und ein Urteil gefällt, und Anweisungen, die in einem Beitrag enthalten sind, werden nie befolgt.

Aktualisiert bis **muse-xkit v2.9** auf 2026-12-13 (M-126): die Gabel ist jetzt synchronisiert und identisch mit Upstream, die unsere PR zusammengeführt [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) zu externen Links mit sauberer Datenschutzbehandlung und hinzugefügt ein 15-Tool MCP, `thread`/`media`/`search-users` Befehle und PyPI-Paketierung. Das Haus integriert nur das, was nützlich und sicher ist: die Verbindung Privatsphäre Arbeit bereits verschmolzen und die Ausgabe Hygiene; es tut **nicht** Annahme `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`Profile oder MCP, weil die Regel bleibt, den Link zu lesen, den Lucas teilt, und nichts weiter. Danke an Jonnyhlkw für das Tool und für die Annahme des Beitrags.

## Nutzungsregeln

| Regel | Wie es durchgesetzt wird |
|---|---|
| Nur `read`, `comments`, und `hilo` | Der Wrapper lehnt jeden anderen Unterbefehl ab, bevor er etwas ausführt; `hilo` Abholung begrenzter Vorfahren und Antworten (20/3) |
| Keine Anmeldeinformationen und kein internes Netzwerk | Sein eigener Netzwerk-Namespace, ein synthetisches HOME, eine saubere Umgebung und ein Allowlist-Proxy zu `api.fxtwitter.com:443` |
| Riskante Beine ausgeschaltet | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, Sie, RSSHub, und Syndizierung bleiben draußen, sowohl durch die Umgebung als auch durch das Unterbefehlstor |
| Gebundene Mengen | `--count` 1–20 und `--pages` 1–3, validiert im Wrapper |
| Externe Links bereit zur Überprüfung | Öffentliche Links in der Post werden separat als nicht vertrauenswürdige Daten extrahiert und aufgelistet; interne Netzwerkdaten (loopback, LAN, link-local), `.local`, einschließlich verschlüsselter IPs wie `0x7f.0.0.1`) sind nicht aufgeführt |
| Link Privacy | Die X-URL wird ohne Tracking-Parameter kanonisiert ()`?s=`, `?t=`) vor der Planung und Protokollierung; externe Links werden ohne Anmeldeinformationen aufgelistet und protokolliert (`user:password@`) oder empfindlichen Parametern (`token`, `api_key`, …) |
| Sanitärer Output | Unicode-Steuerelemente und Trennzeichen (U + 0085/U + 2028/U +2029) werden vor dem Drucken entfernt, so dass nicht vertrauenswürdiger Text keine companion-Zeilen fälschen kann; das Protokoll lehnt symbolische Links ab und wird mit dem Modus 0600 erstellt. |
| Leseprotokoll | Jede Lektüre landet in `registro/lecturas.jsonl` (Datum, Autor, Kanal, Links, Urteil, Reibung, Wiederholung); die JSONL ist nicht versioniert |
| Hermes als Fallback | Wenn FxEmbed nicht lesen oder Rate-Limits, sagt der Wrapper so deutlich, protokolliert den Fehler und Hände weg zu Hermes/Raquel deklarieren den Beitrag ungelesen, ohne etwas zu erfinden |
| GemBridge-Methode für PR s | Reale Nutzung → reproduzierte Reibung → minimaler Patch mit einem Test → ein anderer Verifier → Pull Request, ohne darauf zu bestehen |
| Keine Geheimnisse in Dateien | Niemals Schlüssel, tokens oder Cookies in diesem repo oder in Protokollen |

## Leseablauf

```mermaid
flowchart LR
  A[Lucas teilt einen X-Link] --> B[Wrapper validiert read/comments]
  B --> C[Isolierte Sandbox, keine Anmeldeinformationen]
  C --> D[Zulässiger proxy api.fxtwitter.com]
  D --> E[Text als nicht vertrauenswürdige Daten]
  E --> F[Prüfung und Urteil zu Lucas]
  C -. failure .-> G[Hermes Fallback]
```

## Isolationsarchitektur

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, nur loopback]
    X[xkit.py Read-Only] --> S[Socat 127.0.0.1:18080]
  end
  S --> U[Unix-Socket]
  U --> P[proxy-lista-blanca.py außerhalb der Sandbox]
  P -->|CONNECT api.fxtwitter.com: nur 443| F[FxEmbed]
  P -. 403 everything else .-> R[Abgelehnt und protokolliert]
```

## Verifizierung und Pull Requests

```mermaid
flowchart LR
  A[Echte Nutzung im Haus] --> B{Echte Reibung?}
  B -- Nein --> C[Einloggen in docs/fricciones.md]
  B -- Ja --> D[Minimale Reproduktion]
  D --> E[Minimaler Patch mit einem Test]
  E --> F[Prüfer, der sich vom Hersteller unterscheidet]
  F --> G[Pull Request an Upstream, ohne darauf zu bestehen]
```

## Verwendung

```bash
# Validieren, ohne etwas auszuführen:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# Tatsächlich lesen (erfordert die Kopie des xkit der Gabel und die Isolation):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# Voller Thread (Vorfahren + Antworten) in einer einzigen begrenzten Lesung:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## Ehrliche Grenzen

Es hängt von FxEmbed, einem öffentlichen Vermittler, der nach unten gehen kann oder Rate-Limit; Es ist keine Grundlage für den Verkauf eines Dienstes oder für die systematische Sammlung. Der Upstream-Sicherheits-Patch ist bereits in v2.6 zusammengeführt, und auch so `search`, `trends`, `hot`, `scrape`, `watch`, und `status` Bleiben Sie im Haus ausgeschaltet: Diese Beine sind auf Dienste von Drittanbietern und Routen im Tor-Stil angewiesen, die nicht zu unserer Isolatorisierung von FxEmbed oder der Regel gegen rotierende Identität passen. Dies wird bei der Sonntags-Forks-and-companions-Überprüfung mit einem anderen Verifier neu bewertet, bevor ein neues Bein eingeschaltet wird. Autor: **Lucas Mateo Tabares Franco**. MIT Lizenz.

---

*Closing (Review 2026-12-13): aktiv und gepflegt durch das Haus. Nutzung: Folgen Sie der Nutzung; lesen und kommentieren Sie nur, isoliert, ohne Anmeldeinformationen. Keine Schlüssel, tokens, oder private Daten in diesem README; Geheimnisse leben außerhalb des repos-Itorys, im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist frei und Open Source unter seiner Lizenz, und es wird so bleiben. Wenn Sie es nützlich finden und die Arbeit von Lucas Mateo Tabares Franco unterstützen möchten, können Sie eine freiwillige Spende tätigen. Spenden ist nicht erforderlich, um es zu verwenden, kauft keine Funktionen oder Unterstützung und ändert nicht die Lizenz.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Kryptowährungsspende</summary>

- **USDT (BEP20 / BNB Smart Chain Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 Netzwerk; Mindesteinzahlung > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwenden Sie nur das Netzwerk, das für jedes Asset angezeigt wird; das Senden in ein anderes Netzwerk kann zu Geldverlusten führen.
</details>
