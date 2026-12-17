<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MITライセンス](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![スコープ](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![資格情報](https://img.shields.io/badge/credenciales-ninguna-red)

家の companion のための [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (フォーク): [iglm/muse-xkit](https://github.com/iglm/muse-xkit))、順序によって2026-12-12で採用されて **Lucas Mateo Tabares Franco** Hermesの料金のお金とこのルートがないので、Xリンクを読んで公式のルートとして、彼は株式をリンクします。 この方法を読み込むことは、常に信頼できないデータとして扱われます。それはチェックされ、評論が与えられ、ポストに含まれる指示は従わない。

更新情報 **muse-xkit v2.9** 2026-12-13 (M-126): フォークは、PR を結合した上流と同期し、 [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) 外部リンクでは、清潔なプライバシー処理と15tool MCPを追加し、 `thread`/`media`/`search-users` コマンドとPyPIパッケージ。 家は便利で安全なものだけを統合します:リンクのプライバシーは既に統合され、出力衛生; それは行います **コメントはありません** 採用について `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, プロファイル, または MCP, ルールは、リンクルカス株式を読んで残っているので、, これ以上の何も. ツールのJonnyhlkwのおかげで、貢献を受け入れる。

## 利用ルール

| ルール | 強制される方法 |
|---|---|
| 詳しくはこちら `read`, `comments`, と `hilo` | ラップパーは、何かを実行する前に、他のサブコマンドを拒否します。 `hilo` フェッチは先祖と返信をバインド (20/3) |
| 資格情報なし、社内ネットワークなし | 独自のネットワーク名空間、合成ホーム、クリーンな環境、および手帳プロキシ `api.fxtwitter.com:443` |
| 危険な足はオフに切り替えました | Tor、Nitter、Startpage、DDG、SearXNG、Exa、Tavily、あなた、RSSHubおよび合成の滞在、環境およびsubcommandのゲートを通って |
| 曲げられた量 | `--count` 1～20 および `--pages` 1–3、ラッパーで検証 |
| 外部リンクの見直し | 投稿中のパブリックリンクは、信頼できないデータとして別々に抽出され、リストされています。内部ネットワークのもの(loopback、LAN、link-local、 `.local`、のような符号化された IPs を含む `0x7f.0.0.1`) リストされていない |
| プライバシーの考え方 | X URL は、パラメータを追跡せずに正規化されます()`?s=`, `?t=`) 計画とロギング前の; 外部リンクは、資格情報なしでリストされ、記録されます(`user:password@`)または敏感な変数(`token`, `api_key`, …) |
| sanitizedの出力 | Unicode コントロールとセパレータ (U+ 0085/U + 2028/U +2029) は、印刷前にストライプされるので、信頼できないテキストは companion 行を占有することができません。ログはシンボリックリンクを拒否し、モード 0600 で作成されます。 |
| 読書ログ | あらゆる読書土地で `registro/lecturas.jsonl` (日付、著者、チャンネル、リンク、評論、摩擦、繰り返し); JSONL はバージョンアップされていません。 |
| Hermesはフォールバックとして | もし FxEmbed が読み込まれたり、レート・リミットに失敗した場合は、ラッパーはそう明言して、失敗をログアウトし、Hermes/Raquel がポストの未読を宣言するのに手を離すと、何かを上回らない |
| PR s の GemBridge 方法 | 実際の使用 → 再現された摩擦 → テスト → 別の検証 → プルリクエストで最小限のパッチ, 主張なし |
| ファイルの秘密なし | 決してキー、tokens、またはこのrepoのクッキーまたはログ |

## 読み取りフロー

```mermaid
flowchart LR
  A[ルカスがXリンクを共有] --> B[Wrapper が read/comments を検証]
  B --> C[隔離されたサンドボックス、資格情報なし]
  C --> D[Allowlist プロキシ api.fxtwitter.com]
  D --> E[信頼できないデータとしてのテキスト]
  E --> F[ルカスへのチェックと評論]
  C -. failure .-> G[Hermesフォールバック]
```

## 分離アーキテクチャ

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, loopback のみ]
    X[xkit.py 読み込み専用] --> S[ソカット127.0.0.1:18080]
  end
  S --> U[Unixのソケット]
  U --> P[sandbox の外側のプロキシリスト-blanca.py]
  P -->|CONNECT api.fxtwitter.com:443 のみ| F[FxEmbed]
  P -. 403 everything else .-> R[注入され、記録される]
```

## 検証とプルリクエスト

```mermaid
flowchart LR
  A[家の実使用] --> B{本物の摩擦か。}
  B -- なし なし --> C[docs/fricciones.mdのログ]
  B -- お問い合わせ --> D[最小の再生]
  D --> E[テストによる最小パッチ]
  E --> F[生産者とは異なる修飾語]
  F --> G[主張しないで要求を上流に、引っ張って下さい]
```

## 使い方

```bash
# 何も実行せずに検証する:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# 実際に読みます(xkitと分離のフォークのコピーが必要です):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# 単一の境界読書の完全な糸(先祖 + 返信):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## 正直な限界

これは、FxEmbed、ダウンまたはレートリミットに行くことができる公共の仲介に依存します。それは、サービスや体系的な収集のための基礎ではありません。 上流の保安パッチは既にv2.6で統合され、そう `search`, `trends`, `hot`, `scrape`, `watch`, と `status` 自宅で切り替わったまま: これらの足は、サードパーティのサービスやTor -スタイルのルートに依存し、私たちの手札がFxEmbedに分離したり、回転アイデンティティに対するルールに合わない。 これは、日曜日のフォークとcompanionsレビューで再評価されます, 別の検証者と, 新しい脚がオンにされる前に、. 著者: **Lucas Mateo Tabares Franco**.. MITライセンス。

---

*閉鎖(レビュー2026-12-13):家によって活動的、維持される。 使用法: 使用法に従って下さい; 条件無しの分離でだけ読み、コメントを、。 このREADMEのキー、tokens、またはプライベートデータはありません。 秘密は、安全なボルトで、reposの理論外に住んでいます。 著者: Lucas Mateo Tabares Franco 。*

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトは、そのライセンスの下で無料でオープンソースであり、その方法にとどまります。 Lucas Mateo Tabares Francoの作業をサポートしたいと便利だとしたら、自発的な寄付をするかもしれません。 寄付は使用する必要はありません。, 機能やサポートを購入せず、ライセンスを変更しません。.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>仮想通貨の寄付</summary>

- **USDT (BEP20/BNB Smart Chainネットワーク):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoinネットワーク):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron/TRC20ネットワーク;最低の沈殿物> 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各アセットのネットワークのみを使用して、別のネットワークに送信すると、資金の損失が発生する可能性があります。
</details>
