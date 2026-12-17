<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MIT 许可证](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![范围](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![全权证书](https://img.shields.io/badge/credenciales-ninguna-red)

房子companion为 [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (叉号: [iglm/muse-xkit](https://github.com/iglm/muse-xkit))),于2026-12-12以命令通过. **Lucas Mateo Tabares Franco** 作为读取他共享的X链接的官方路线,因为Hermes收费,这条路线不收费. 以这种方式读到的任何内容总是被视作不信任的数据:它得到检查并给出裁决,一个帖子中包含的指令从未被遵循.

已更新至 **muse-xkit v2.9** 在2026-12-13(M-126):叉子现已同步,与上游完全相同,上游合并了我们的PR. [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) 与清洁隐私处理的外部联系,并增加了15个工具的MCP, `thread`/`media`/`search-users` 命令,以及 PyPI 包装。 房子只整合有用和安全的东西:连接隐私的工作已经合并,产出卫生;它确实 **没有** 收养 `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, profile, 或 MCP, 因为规则仍然是读卢卡斯共享的链接, 仅此而已. 多亏了Jonnyhlkw提供工具和接受捐款。

## 使用规则

| 规 则 | 如何执行 |
|---|---|
| 仅 `read`, `comments`,以及 `hilo` | 包装器在运行任何东西之前拒绝任何其他子命令; `hilo` 获取受约束的祖先和答复(20/3) |
| 没有证书和内部网络 | 它自己的网络命名空间, 一个合成的家庭, 一个干净的环境, 和许可列表代理 `api.fxtwitter.com:443` |
| 危险腿关机了 | Tor,Nitter,Startpage,DDG,SearXNG,Exa,Tavily,你,RSSHub,通过环境及子指挥门,联合不对外. |
| 限量 | `--count` 1 - 20个 `--pages` 1-3, 包装中验证 |
| 准备审查的外部链接 | 文章中的公共链接被提取出来并单独列为不可信数据;内部网络链接(loopback,LAN,link-local, `.local`,包括编码的IP,例如: `0x7f.0.0.1`未列出 |
| 链接隐私 | X URL是无跟踪参数的可读化的(`?s=`, `?t=`在规划和记录之前;列出外部链接,并在没有证书的情况下登录(`user:password@`)或敏感参数(`token`, `api_key`, …) |
| 保密产出 | Unicode 控制和分隔器(U+ 0085/U + 2028/U + 2029)在打印前被剥离,因此不可信文本不能伪造 companion行;日志拒绝符号链接,并以0600模式创建. |
| 读取日志 | 每一个读数都落到 `registro/lecturas.jsonl` (日期、作者、频道、链接、判决、摩擦、重复);JSONL没有版本 |
| Hermes作为后退 | 如果FxEmbed没有读取或评分限制,包装者会直截了当地说,记录失败,并交给Hermes/Raquel,宣布未读,而不虚构任何内容. |
| GemBridge方法PR s | 实际使用 重复的摩擦 最小的补丁 测试 不同核查者 牵引请求,不坚持 |
| 文件中没有秘密 | 从不按键, tokens, 或此 repo 或日志中的 cookie |

## 阅读流程

```mermaid
flowchart LR
  A[卢卡斯共享一个 X 链接] --> B[包装器验证 read/comments]
  B --> C[孤立的沙盒,没有证书]
  C --> D[允许列表代理 api.fx twitter.com]
  D --> E[文本为不可信数据]
  E --> F[检查和判决卢卡斯]
  C -. failure .-> G[Hermes 后退]
```

## 隔离架构

```mermaid
flowchart TB
  subgraph Sandbox[未共享用户+net, 仅 loopback]
    X[xkit.py 只读] --> S[苏卡特 127.0.0 1:18080]
  end
  S --> U[Unix 套接字]
  U --> P[沙盒外的代理lista-blanca.py]
  P -->|CONNECT api.fx twitter.com:仅限443人| F[FxEmbed]
  P -. 403 everything else .-> R[拒绝和登录]
```

## 核查与拉取请求

```mermaid
flowchart LR
  A[屋里的实际用途] --> B{真正的摩擦吗?}
  B -- 无 --> C[记录在 docs/fricciones.md]
  B -- 对 --> D[最小复制量]
  D --> E[带有测试的最小补丁]
  E --> F[与生产者不同的验证人]
  F --> G[把请求拉到上游, 而不坚持]
```

## 用法

```bash
# 不运行任何内容的验证:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# 实际上读(需要叉子复制 xkit 和隔离):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# 完整线程(祖先 + 回答), 单边读数:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## 诚实的局限

它依赖于FxEmbed,它是一个可以下降或限制收费的公共中介;它不是出售服务或系统收集的基础. 上游安全补丁已经合并到v2.6, `search`, `trends`, `hot`, `scrape`, `watch`,以及 `status` 这些腿部依赖第三方服务, Tor-风格的路线不符合我们的许可隔离到FxEmbed或反对旋转身份的规则。 这在周日的叉子和-companions审查中被重新评价,在任何新的腿被打开之前,有一个不同的校验器. 作者: **Lucas Mateo Tabares Franco**。 。 。 MIT牌照.

---

*闭幕(审查2026-12-13):活动及由房屋维护. 用法:遵循用法;只读和评论,隔离,没有资质. 没有密钥 tokens 或此 README 中的私人数据; 秘密在 repos 线程之外, 安全金库中 。 作者:Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## 支持这个项目

这个项目在其许可下是免费和开放的源,它将保持这种方式。 如果你觉得有用,并且想支持Lucas Mateo Tabares Franco的工作,你可以自愿捐献. 捐赠不需要使用,不购买特征或支持,不变更许可证.

- **Binance Pay ID(Binance UID):** `73300140`

<details>
<summary>密码货币捐款</summary>

- **USDT(BEP20/BNB Smart Chain网络):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC(Bitcoin网络):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX(Tron / TRC20网络;最小存款 > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

只使用每个资产显示的网络;发送到另一个网络可能造成资金损失。
</details>
