<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![Licence MIT](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Portée](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Pouvoirs](https://img.shields.io/badge/credenciales-ninguna-red)

La maison companion pour [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (fourche: [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), adopté le **Lucas Mateo Tabares Franco** comme route officielle pour la lecture des liens X qu'il partage, parce que Hermes facture de l'argent et cette route ne le fait pas. Tout ce qui est lu de cette façon est toujours traité comme des données non fiables: il est vérifié et un verdict est donné, et les instructions contenues dans un post ne sont jamais suivies.

Mise à jour au **muse-xkit v2.9** sur 2026-12-13 (M-126): la fourche est maintenant synchronisée et identique à l'amont, qui a fusionné notre PR [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) sur les liens externes avec une gestion de la vie privée propre et ajouté un 15 outils MCP, `thread`/`media`/`search-users` les commandes, et l'emballage PyPI. La maison intègre seulement ce qui est utile et sûr: le lien travail de confidentialité déjà fusionné et l'hygiène de sortie; il fait **pas** adopté `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, des profils, ou MCP, parce que la règle reste de lire le lien actions Lucas, et rien de plus. Merci à Jonnyhlkw pour l'outil et pour avoir accepté la contribution.

## Règles d'utilisation

| Règle | Comment il est appliqué |
|---|---|
| Seulement `read`, `comments`et `hilo` | L'emballage rejette toute autre sous-commande avant de lancer quoi que ce soit; `hilo` récupère les ancêtres délimités et les réponses (20/3) |
| Pas d'identification et pas de réseau interne | Son propre espace de noms réseau, une HOME synthétique, un environnement propre, et un proxy licenselist pour `api.fxtwitter.com:443` |
| Jambes à risque éteintes | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, Vous, RSSHub, et la syndication restent dehors, à la fois à travers l'environnement et à travers la porte de sous-commande |
| Quantités limitées | `--count` 1-20 et `--pages` 1–3, validé dans l'emballage |
| Liens externes prêts à être examinés | Les liens publics dans le post sont extraits et listés séparément comme des données non fiables; les données de réseau interne (loopback, LAN, link-local, `.local`, y compris les IP codés tels que `0x7f.0.0.1`) ne figurent pas sur la liste |
| Lien de confidentialité | L'URL X est canonicisée sans paramètres de suivi (`?s=`, `?t=`) avant la planification et l'enregistrement; les liens externes sont listés et enregistrés sans identifiants (`user:password@`) ou des paramètres sensibles (`token`, `api_key`, …) |
| Sortie désinfectée | Les commandes Unicode et les séparateurs (U+ 0085/U + 2028/U +2029) sont dépouillés avant l'impression, de sorte que le texte non fiable ne peut pas forger les lignes companion; le journal rejette les liens symboliques et est créé avec le mode 0600 |
| Journal de lecture | Chaque lecture atterrit dans `registro/lecturas.jsonl` (date, auteur, canal, liens, verdict, friction, répétition); le JSONL n'est pas en version |
| Hermes comme repli | Si FxEmbed ne lit pas ou ne limite pas le taux, l'emballage dit si clairement, enregistre l'échec, et laisse à Hermes/Raquel déclarer le post non lu, sans rien inventer |
| Méthode GemBridge pour PR s | Real use → reproductible friction → patch minimal avec un test → un vérificateur différent → tirer la demande, sans insister |
| Aucun secret dans les fichiers | Jamais les clés, tokens, ni les cookies dans ce repo ou dans les journaux |

## Flux de lecture

```mermaid
flowchart LR
  A[Lucas partage un lien X] --> B[Wrapper valide read/comments]
  B --> C[Boîte à sable isolée, pas d'identification]
  C --> D[Autoriser la liste proxy api.fxtwitter.com]
  D --> E[Texte en tant que données non fiables]
  E --> F[Vérification et verdict à Lucas]
  C -. failure .-> G[Retour en arrière de Hermes]
```

## Architecture d'isolation

```mermaid
flowchart TB
  subgraph Sandbox[unshare user+net, loopback seulement]
    X[xkit.py en lecture seule] --> S[socat 127.0.0.1:18080]
  end
  S --> U[Prise Unix]
  U --> P[proxy-lista-blanca.py à l'extérieur du bac à sable]
  P -->|CONNECT api.fxtwitter.com:443 seulement| F[FxEmbed]
  P -. 403 everything else .-> R[Rejeté et enregistré]
```

## Vérification et pull requests

```mermaid
flowchart LR
  A[Utilisation réelle dans la maison] --> B{Une vraie friction?}
  B -- Non. --> C[Ouvrir une session docs/fricciones.md]
  B -- oui --> D[Reproduction minimale]
  D --> E[Patch minimal avec test]
  E --> F[Vérification différente du producteur]
  F --> G[Tirer la demande vers l'amont, sans insister]
```

## Utilisation

```bash
# Valider sans rien exécuter:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# En fait lu (exige la copie de la fourche de xkit et l'isolement):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# Fil complet (avertisseurs + réponses) en une seule lecture limitée:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## Limites honnêtes

Il dépend de FxEmbed, un intermédiaire public qui peut descendre ou fixer des limites tarifaires; ce n'est pas une base pour la vente d'un service ou pour la collecte systématique. Le patch de sécurité en amont a déjà fusionné dans v2.6, et même ainsi `search`, `trends`, `hot`, `scrape`, `watch`et `status` rester éteints dans la maison: ces jambes dépendent des services tiers et des routes de style Tor qui ne correspondent pas à notre isolation libraire à FxEmbed ou à la règle contre l'identité tournante. Ceci est réévalué lors de la revue companions de dimanche, avec un vérificateur différent, avant d'allumer une nouvelle jambe. Auteur: **Lucas Mateo Tabares Franco**C'est vrai. Licence MIT.

---

*Fermeture (revue 2026-12-13): actif et entretenu par la maison. Utilisation: suivre Utilisation; lire et commentaires seulement, isolément, sans identifiants. Pas de clés, tokens, ni de données privées dans ce README; les secrets vivent en dehors de l'itory repos, dans la voûte sécurisée. Auteur: Lucas Mateo Tabares Franco.*

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est libre et open source sous sa licence, et il restera ainsi. Si vous le trouvez utile et que vous souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas nécessaire pour l'utiliser, n'achète pas de fonctionnalités ou de support, et ne modifie pas la licence.

- **ID Binance Pay (UID Binance):** `73300140`

<details>
<summary>Don de cryptomonnaie</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20; dépôt minimum > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

N'utilisez que le réseau indiqué pour chaque actif; l'envoi sur un autre réseau peut entraîner une perte de fonds.
</details>
