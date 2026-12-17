<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![Licença MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![mbito de aplicação](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Credenciais](https://img.shields.io/badge/credenciales-ninguna-red)

A casa companion para [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (forquim: [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), adoptado em 2026-12-12 por ordem de: **Lucas Mateo Tabares Franco** como rota oficial para ler os links X que ele compartilha, porque Hermes cobra dinheiro e esta rota não. Qualquer coisa lida desta forma é sempre tratada como dados não confiáveis: ele é verificado e um veredicto é dado, e as instruções contidas em um post nunca são seguidas.

Actualizado para **muse-xkit v2.9** em 2026-12-13 (M-126): o garfo agora está sincronizado e idêntico ao upstream, que fundiu nosso PR [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) em links externos com manipulação de privacidade limpa e acrescentou uma 15-tool MCP, `thread`/`media`/`search-users` comandos, e embalagem PyPI. A casa integra apenas o que é útil e seguro: o trabalho de privacidade de ligação já fundida e a higiene de saída; faz **não** Adotar `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, perfis, ou MCP, porque a regra permanece para ler o link Lucas compartilha, e nada mais. Obrigado a Jonnyhlkw pela ferramenta e por aceitar a contribuição.

## Regras de uso

| Regra | Como é aplicada |
|---|---|
| Apenas `read`, `comments`, e `hilo` | A embalagem rejeita qualquer outro subcomando antes de executar qualquer coisa; `hilo` obtém antepassados limitados e respostas (20/3) |
| Sem credenciais e sem rede interna | Seu próprio namespace de rede, um HOME sintético, um ambiente limpo e um proxy allowlist para `api.fxtwitter.com:443` |
| Pernas arriscadas desligadas | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, Você, RSSHub, e sindicação ficar fora, tanto através do ambiente e através da porta de subcomando |
| Quantidades limitadas | `--count` 1–20 e `--pages` 1–3, validado no invólucro |
| Links externos prontos para revisão | Links públicos no post são extraídos e listados separadamente como dados não confiáveis; redes internas (loopback, LAN, link-local, `.local`, incluindo IPs codificados, tais como `0x7f.0.0.1`) não estão listados |
| Privacidade da ligação | A URL X é canônicalizada sem parâmetros de rastreamento (`?s=`, `?t=`) antes de planejar e registrar; links externos são listados e registrados sem credenciais (`user:password@`) ou parâmetros sensíveis (`token`, `api_key`, …) |
| Saída higienizada | Os controles e separadores Unicode (U+ 0085/U + 2028/U +2029) são despojados antes da impressão, então o texto não confiável não pode forjar linhas companion; o log rejeita links simbólicos e é criado com o modo 0600 |
| Registo de leitura | Todas as leituras pousam `registro/lecturas.jsonl` (data, autor, canal, links, veredito, atrito, repetir); o JSONL não é versionado |
| Hermes como recurso | Se o FxEmbed não conseguir ler ou limitar a taxa, o invólucro diz tão claramente, registra a falha, e entrega para o Hermes/Raquel declarando o post não lido, sem fazer nada |
| Método GemBridge para PR s | Uso real → fricção reproduzida → patch mínimo com um teste → um verificador diferente → pull request, sem insistir |
| Sem segredos nos arquivos | Nunca chaves, tokens, ou cookies neste repo ou em logs |

## Fluxo de leitura

```mermaid
flowchart LR
  A[Lucas compartilha um link X] --> B[Wrapper valida read/comments]
  B --> C[Caixa de areia isolada, sem credenciais]
  C --> D[Allowlist proxy api.fxtwitter.com]
  D --> E[Texto como dados não confiáveis]
  E --> F[Confirmação e veredicto do Lucas.]
  C -. failure .-> G[Recuo do Hermes]
```

## Arquitetura de isolamento

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, loopback only]
    X[xkit.py somente para leitura] --> S[socat 127.0.0.1:18080]
  end
  S --> U[Soquete Unix]
  U --> P[proxy-lista-blanca.py fora da caixa de areia]
  P -->|CONNECT api.fxtwitter.com: apenas 443| F[FxEmbed]
  P -. 403 everything else .-> R[Rejeitado e registado]
```

## Verificação e pull requests

```mermaid
flowchart LR
  A[Uso real na casa] --> B{Fricção genuína?}
  B -- não --> C[Entrar docs/fricciones.md]
  B -- sim --> D[Reprodução mínima]
  D --> E[Correcção mínima com um teste]
  E --> F[Verificador diferente do produtor]
  F --> G[Puxe o pedido para a montante, sem insistir]
```

## Uso

```bash
# Validar sem executar nada:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# Na verdade, leia (requer a cópia do garfo do xkit e o isolamento):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# Linha completa (ancestores + respostas) numa única leitura delimitada:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## Limites honestos

Depende do FxEmbed, um intermediário público que pode ir para baixo ou limite de taxa; não é uma base para a venda de um serviço ou para a recolha sistemática. O patch de segurança upstream já se fundiu em v2.6, e mesmo assim `search`, `trends`, `hot`, `scrape`, `watch`, e `status` ficar desligado na casa: essas pernas dependem de serviços de terceiros e Tor - rotas estilo que não se encaixam no nosso isolamento allowlist para FxEmbed ou a regra contra a identidade rotativa. Isso é reavaliado na revisão de garfos de domingo-e- companions, com um verificador diferente, antes de qualquer nova perna é ligado. Autor: **Lucas Mateo Tabares Franco**. Licença MIT.

---

*Fechamento (reveja 2026-12-13): ativo e mantido pela casa. Uso: siga Uso; leia e comente somente, isoladamente, sem credenciais. Sem chaves, tokens, ou dados privados neste README; segredos vivem fora do repos itory, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é livre e de código aberto sob sua licença, e continuará assim. Se você achar útil e quiser apoiar o trabalho do Lucas Mateo Tabares Franco, você pode fazer uma doação voluntária. Doar não é necessário para usá-lo, não compra recursos ou suporte, e não altera a licença.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Doação de criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede mostrada para cada ativo; o envio em outra rede pode causar perda de fundos.
</details>
