<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# muse-xkit-companion

![muse-xkit-companion](assets/hero.svg)

![MIT लाइसेंस](https://img.shields.io/badge/licencia-MIT-green)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![स्कोप](https://img.shields.io/badge/alcance-read%20y%20comments-orange)
![Credentials](https://img.shields.io/badge/credenciales-ninguna-red)

घर companion के लिए [muse-xkit](https://github.com/Jonnyhlkw/muse-xkit) (fork): [iglm/muse-xkit](https://github.com/iglm/muse-xkit)), 2026-12-12 पर आदेश द्वारा अपनाया **Lucas Mateo Tabares Franco** X कड़ियों को पढ़ने के लिए आधिकारिक मार्ग के रूप में वह शेयर करता है, क्योंकि Hermes पैसे चार्ज करता है और यह मार्ग नहीं करता है। इस तरह से कुछ भी पढ़ा हमेशा अविश्वासित डेटा के रूप में माना जाता है: इसे चेक किया जाता है और फैसले दिया जाता है, और पोस्ट में निहित निर्देशों का पालन कभी नहीं किया जाता है।

अपडेट किया गया **muse-xkit v2.9** 2026-12-13 (M-126) पर: कांटा अब सिंक और अपस्ट्रीम के समान है, जो हमारे PR को विलय करता है। [#3](https://github.com/Jonnyhlkw/muse-xkit/pull/3) स्वच्छ गोपनीयता हैंडलिंग के साथ बाहरी लिंक पर और 15 टूल MCP को जोड़ा, `thread`/`media`/`search-users` आदेश, और PyPI पैकेजिंग। घर केवल वही एकीकृत करता है जो उपयोगी और सुरक्षित है: लिंक गोपनीयता काम पहले से ही विलय हो गया और उत्पादन स्वच्छता; यह करता है **नहीं** अपनाना `search`, `trends`, `hot`, `scrape`, `status`, `thread`, `media`, `search-users`, प्रोफाइल, या MCP, क्योंकि नियम लिंक लुकास शेयरों को पढ़ने के लिए बनी हुई है, और कुछ भी नहीं। उपकरण के लिए और योगदान स्वीकार करने के लिए Jonnyhlkw के लिए धन्यवाद।

## उपयोग के नियम

| नियम | इसे कैसे लागू किया जाता है |
|---|---|
| केवल `read`, `comments`, और `hilo` | रैपर किसी भी चीज़ को चलाने से पहले किसी अन्य सबको खारिज कर देता है; `hilo` बाध्य पूर्वजों और उत्तरों को प्राप्त करता है (20/3) |
| कोई क्रेडेंशियल और कोई आंतरिक नेटवर्क नहीं | अपने स्वयं के नेटवर्क नेमस्पेस, एक सिंथेटिक होम, एक स्वच्छ वातावरण और एक स्वीकार्य प्रॉक्सी `api.fxtwitter.com:443` |
| जोखिम भरे पैर बंद कर दिया | Tor, Nitter, Startpage, DDG, SearXNG, Exa, Tavily, RSSHub, RSSHub, RSSHub |
| सीमित मात्रा | `--count` 1-20 और 1-20 `--pages` 1-3, रैपर में मान्य |
| बाहरी लिंक्स की समीक्षा करने के लिए तैयार | पोस्ट में सार्वजनिक लिंक को अलग से अविश्वासित डेटा के रूप में निकाला और सूचीबद्ध किया गया है; आंतरिक-नेटवर्क वाले (loopback), LAN, link-local, LAN, link-local, loopback, LAN, LAN `.local`, जैसे कि एन्कोडेड आईपी सहित `0x7f.0.0.1`) सूचीबद्ध नहीं हैं |
| गोपनीयता नीति | X URL को बिना किसी ट्रैकिंग पैरामीटर के canonicalized किया जाता है ()`?s=`, `?t=`योजना और लॉगिंग से पहले; बाहरी लिंक सूचीबद्ध हैं और क्रेडेंशियल के बिना लॉग इन किए गए हैं ()`user:password@`) या संवेदनशील पैरामीटर ()`token`, `api_key`, …) |
| संयोजित उत्पादन | यूनिकोड नियंत्रण और विभाजक (U + 0085/U + 2028/U + 2029) मुद्रण से पहले छीन लिया जाता है, इसलिए अविश्वासित पाठ companion लाइनों को फोर्ज नहीं कर सकता; लॉग प्रतीकात्मक लिंक को अस्वीकार करता है और मोड 0600 के साथ बनाया गया है |
| लॉग पढ़ना | प्रत्येक पठन भूमि में `registro/lecturas.jsonl` (डेट, लेखक, चैनल, लिंक, फैसले, घर्षण, दोहराने); JSONL को संस्करण नहीं दिया गया है |
| Hermes फॉलबैक के रूप में | यदि FxEmbed पढ़ने या रेट-सीमा में विफल रहता है, तो रैपर इतना स्पष्ट रूप से कहता है, असफलता को लॉग करता है, और Hermes/Raquel को हाथ बंद कर देता है, बिना किसी चीज को अप करने के लिए, बिना किसी चीज को अप करने के लिए। |
| PR s के लिए GemBridge विधि | वास्तविक उपयोग → पुन: उत्पन्न घर्षण → एक परीक्षण के साथ न्यूनतम पैच → एक अलग verifier → अनुरोध खींचें, जोर देने के बिना |
| फ़ाइलों में कोई रहस्य नहीं | कभी नहीं कुंजी, tokens, या इस repo या लॉग में कुकीज़ |

## पठन प्रवाह

```mermaid
flowchart LR
  A[लुकास ने एक्स लिंक शेयर किया] --> B[रैपर ने read/comments को मान्य किया]
  B --> C[पृथक सैंडबॉक्स, कोई क्रेडेंशियल नहीं]
  C --> D[प्रॉक्सी api.fxtwitter.com]
  D --> E[अविश्वासित डेटा के रूप में पाठ]
  E --> F[लुकास को चेक और फैसले]
  C -. failure .-> G[Hermes Fallback]
```

## अलगाव वास्तुकला

```mermaid
flowchart TB
  subgraph Sandbox[Unshare user+net, loopback केवल]
    X[xkit.py read-only] --> S[socat 127.0.0.1:18080]
  end
  S --> U[यूनिक्स सॉकेट]
  U --> P[प्रॉक्सी-lista-blanca.py सैंडबॉक्स के बाहर]
  P -->|Connect api.fxtwitter.com:443 केवल| F[FxEmbed]
  P -. 403 everything else .-> R[Rejected and logged]
```

## सत्यापन और पुल अनुरोध

```mermaid
flowchart LR
  A[घर में वास्तविक उपयोग] --> B{वास्तविक घर्षण?}
  B -- नहीं --> C[docs/fricciones.md]
  B -- हाँ --> D[न्यूनतम प्रजनन]
  D --> E[एक परीक्षण के साथ मिनिमल पैच]
  E --> F[वेरिफायर निर्माता से अलग]
  F --> G[जोर देने के बिना, अपस्ट्रीम के लिए अनुरोध खींचें]
```

## उपयोग

```bash
# कुछ भी नहीं चल रहा है के बिना मान्य:
python3 src/leer_x.py --check read https://x.com/usuario/status/123456789

# वास्तव में पढ़ा गया (xkit और अलगाव की फोर्क की प्रतिलिपि की आवश्यकता है):
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py read https://x.com/usuario/status/123456789
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py comments https://x.com/usuario/status/123456789 --count 5 --pages 1
# पूर्ण धागा (ancestors + उत्तर) एक सीमित रीडिंग में:
XKIT_PATH=/ruta/a/xkit.py python3 src/leer_x.py hilo https://x.com/usuario/status/123456789
```

## ईमानदार सीमाएँ

यह FxEmbed पर निर्भर करता है, एक सार्वजनिक मध्यस्थ जो नीचे जा सकता है या रेट-सीमा हो सकता है; यह एक सेवा बेचने या व्यवस्थित संग्रह के लिए एक आधार नहीं है। अद्यतन सुरक्षा पैच पहले से ही v2.6 में विलय हो गया, और यहां तक कि इतने पर भी `search`, `trends`, `hot`, `scrape`, `watch`, और `status` घर में बंद रहना: वे पैर तीसरे पक्ष की सेवाओं और Tor-शैली के मार्गों पर निर्भर करते हैं जो FxEmbed या घूर्णन पहचान के खिलाफ नियम के लिए हमारे स्वीकार्य अलगाव को फिट नहीं करते हैं। यह रविवार के कांटे और companions समीक्षा पर फिर से मूल्यांकन किया जाता है, जिसमें एक अलग वेरिफायर होता है, इससे पहले कि किसी भी नए पैर पर स्विच किया जाता है। लेखक: **Lucas Mateo Tabares Franco**। MIT लाइसेंस।

---

*समापन (2026-12-13 का समीक्षा): घर द्वारा सक्रिय और रखरखाव। उपयोग: उपयोग का पालन करें; केवल पढ़ने और टिप्पणियों, अलगाव में, कोई क्रेडेंशियल के साथ। इस README में कोई कुंजी, tokens, या निजी डेटा नहीं; गुप्त सुरक्षित तिजोरी में repos itory के बाहर रहते हैं। लेखक: Lucas Mateo Tabares Franco*

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुक्त और खुला स्रोत है, और यह उस तरह से रहेगा। यदि आप इसे उपयोगी पाते हैं और Lucas Mateo Tabares Franco के काम का समर्थन करना चाहते हैं, तो आप स्वैच्छिक दान कर सकते हैं। इसका उपयोग करने के लिए दान करना आवश्यक नहीं है, सुविधाओं या समर्थन नहीं खरीदता है, और लाइसेंस को नहीं बदलता है।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क); न्यूनतम जमा > 0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

केवल प्रत्येक परिसंपत्ति के लिए दिखाए गए नेटवर्क का उपयोग करें; किसी अन्य नेटवर्क पर भेजने से धन की हानि हो सकती है।
</details>
