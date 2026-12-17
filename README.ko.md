<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MIT 라이센스](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![뚱 베어](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![관련 상품](https://img.shields.io/badge/credenciales-ninguna-red)

집 companion 용 [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (포크: [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), 2026-12-12에 순서에 채택해 **Lucas Mateo Tabares Franco** X 링크를 읽는 공식 경로로, Hermes는 돈을 청구하고이 경로는 아닙니다. 이 방법을 읽는 것은 항상 신뢰할 수없는 데이터로 처리됩니다: 그것은 검사되고 verdict가 주어집니다. 그리고 게시물에 포함 된 지침은 결코 따르지 않습니다.

에 의해 **muse-xkit v2.9** 2026-12-13 (M-126): 포크는 이제 PR 합병과 동일합니다. [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) 깨끗한 개인 정보 취급과 외부 링크에 15tool MCP를 추가, `thread`/`media`/`search-users` 명령 및 PyPI 포장. 이 집은 유용하고 안전합니다: 링크 개인 정보 보호는 이미 합병 및 출력 위생; 그것은 **뚱 베어** 지원하다 `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, 프로파일, 또는 MCP, 규칙은 링크 루카스 주식을 읽기 위해 남아 있기 때문에, 아무것도 더. 도구에 대한 Jonnyhlkw 덕분에 기여를 수락합니다.

## 사용 규칙

| 【특전】 | 어떻게 시행하나요? |
|---|---|
| 지원하다 `read`, `comments`, 및 `hilo` | wrapper는 아무것도 달리기 전에 다른 subcommand를 거부합니다; `hilo` 조상과 replies (20/3) |
| credentials 및 내부 네트워크 없음 | 자체 네트워크 네임스페이스, 합성 홈, 깨끗한 환경, 수당 프록시 `api.fxtwitter.com:443` |
| 위험한 다리가 꺼져 | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, 당신, RSSHub, 및 syndication는, 환경과 subcommand 문을 통해서 밖으로 체재합니다 |
| 공급 능력 | `--count` 1–20 과 `--pages` 1–3, 래퍼에서 검증 |
| 외부 링크 검토 준비 | 포스트에 있는 공중 연결은 위탁되지 않는 자료로 따로따로 추출되고 목록으로 만들어집니다; 내부 네트워크 ones (loopback, LAN, link-local, `.local`IP 등 인코딩을 포함한 `0x7f.0.0.1`)는 목록이 아닙니다 |
| 링크 개인 정보 | X URL은 추적 매개 변수없이 canonicalized입니다 (`?s=`, `?t=`) 계획 및 로깅 전에; 외부 링크가 나열되어 있으며 자격 증명없이 로그 (`user:password@`) 또는 과민한 모수 (`token`, `api_key`, …) |
| Sanitized 산출 | Unicode 제어 및 분리기 (U+ 0085/U + 2028/U +2029)는 인쇄하기 전에 벗겨져 있으므로 신뢰할 수없는 텍스트는 companion 라인을 위조 할 수 없습니다. 로그는 상징적 인 링크를 거부하고 모드 0600로 생성됩니다. |
| 자주 묻는 질문 | 모든 독서 땅에 `registro/lecturas.jsonl` (날짜, 저자, 채널, 링크, verdict, 마찰, 반복); JSONL은 버전이 아닙니다. |
| Hermes 를 fallback으로 | FxEmbed가 읽거나 속도 제한을 읽지 못하면, 래퍼는 이렇게 보통 말하고, 실패를 기록하고, Hermes/Raquel에 손을 읽지 않고 게시물을 읽지 못했습니다. |
| GemBridge 방법 PR s | Real use → reproduced 마찰 → 시험을 가진 최소한도 헝겊 조각 → insisting 없이 다른 verifier → 잡아당기기 요구, |
| 파일에 비밀 없음 | 절대 키, tokens, 또는이 repo 또는 로그에 쿠키 |

## 읽기 흐름

```mermaid
flowchart LR
  A[Lucas는 X 링크를 공유합니다] --> B[포장업자는 read/comments를 유효하게 합니다]
  B --> C[고립된 sandbox, credentials 없음]
  C --> D[허용 목록 프록시 api.fxtwitter.com]
  D --> E[untrusted data로 텍스트]
  E --> F[Lucas에 체크 및 verdict]
  C -. failure .-> G[Hermes 가을]
```

## 격리 아키텍처

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, loopback 전용]
    X[xkit.py 읽기 전용] --> S[모델 번호: 127.0.0]
  end
  S --> U[유닉스 소켓]
  U --> P[proxy-lista-blanca.py 외부 sandbox]
  P -->|CONNECT api.fxtwitter.com:443 전용| F[FxEmbed]
  P -. 403 everything else .-> R[자주 묻는 질문]
```

## 검증 및 풀 리퀘스트

```mermaid
flowchart LR
  A[집에서 진짜 사용] --> B{진짜 마찰?}
  B -- 이름 * --> C[docs/fricciones.md에 로그인]
  B -- 이름 * --> D[Minimal 재생산]
  D --> E[테스트와 Minimal 패치]
  E --> F[Verifier는 제작자에서 다릅니다.]
  F --> G[insisting 없이 upstream에 풀 요구]
```

## 사용법

```bash
# 아무것도 달리지 않고 유효:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# 실제로 읽으십시오 (xkit와 고립의 포크의 사본을 요구합니다):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# 단일 경계 판독에서 전체 스레드 (ancestors + replies):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## 솔직한 한계

그것은 FxEmbed, 아래로 갈 수 있는 공중 중간에 달려 있습니다 또는 비율 한계; 그것은 서비스 또는 체계적인 수집을 위한 기초를 판매하지 않습니다. 상류 보안 패치는 이미 v2.6에서 합병, 심지어 그렇게 `search`, `trends`, `hot`, `scrape`, `watch`, 및 `status` 집으로 전환하십시오: 그 다리는 제 3 자 서비스 및 Tor - 스타일 경로에 따라 FxEmbed 또는 회전 ID에 대한 규칙에 따라 허용 목록 고립에 적합하지 않습니다. 이것은 일요일 포크 및 companions 검토에서 다시 평가됩니다. 다른 verifier와 함께, 새로운 다리가 켜지기 전에. 저자: **Lucas Mateo Tabares Franco**... MIT 라이센스.

---

*폐쇄 (review 2026-12-13): 집에서 활성 유지. 사용법: 사용법을 따르십시오; 읽고는 및 코멘트는, 고립에서, credentials 없이 읽습니다. 열쇠 없음, tokens, 또는 이 README에 있는 개인적인 자료; 비밀은 안전한 vault에서 repos 여정외에 살고 있습니다. 저자: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 지원하기

이 프로젝트는 라이센스에 따라 무료 및 오픈 소스이며, 그 방법을 유지할 것입니다. 당신이 유용하고 Lucas Mateo Tabares Franco의 작업을 지원하려는 경우, 당신은 배운 기부를 만들 수 있습니다. 기부는 그것을 사용할 필요가 없습니다, 기능을 구입하지 않습니다 또는 지원, 그리고 라이센스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20/BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron/TRC20 네트워크; 최소한도 예금 > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용; 다른 네트워크에 전송은 자금의 손실을 일으킬 수 있습니다.
</details>
