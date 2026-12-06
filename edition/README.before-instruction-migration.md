# ओपन लॉजिक परियोजना — संपूर्ण हिंदी संस्करण: गणितीय तर्कशास्त्र की पाठ्यपुस्तक *Open Logic Text* का हिंदी अनुवाद

*Open Logic Project — Complete Hindi Edition*

यह [ओपन लॉजिक परियोजना](https://openlogicproject.org/) (Open Logic Project) की गणितीय तर्कशास्त्र की मुक्त
पाठ्यपुस्तक *Open Logic Text* का संपूर्ण हिंदी अनुवाद है: मूल स्रोत की सभी 722 सामग्री-फ़ाइलें, देवनागरी में 991 A4
पृष्ठों की एक PDF पुस्तक और उसके संपादन-योग्य LaTeX स्रोत। भाषा मानक आधुनिक हिंदी (`hi-Deva-IN`) है,
विश्वविद्यालय-स्तर की तर्कशास्त्रीय शैली में और अंतरराष्ट्रीय गणितीय संकेतन के साथ।

[**हिंदी पुस्तक पढ़ें या डाउनलोड करें — PDF, 991 पृष्ठ**](https://github.com/KokunoYumeto/open-logic-hi/releases/download/HI-OLP-PUB-0011/00_OpenLogic_hi-Deva-IN_reader.pdf)

[LaTeX स्रोत और जाँच-अभिलेख — ZIP](https://github.com/KokunoYumeto/open-logic-hi/releases/download/HI-OLP-PUB-0011/01_OpenLogic_hi-Deva-IN_sources_and_provenance.zip) ·
[सभी डाउनलोड](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/HI-OLP-PUB-0011)

## अनुवाद कैसे हुआ

हिंदी अनुवाद और अक्षर-संयोजन कृत्रिम बुद्धि (AI) ने किया है; अनुवाद-अभिलेख में दर्ज मॉडल OpenAI Codex — GPT-5.6
Sol (Ultra) है। अनुवाद का आधार Open Logic Project का LaTeX स्रोत है: `OpenLogicProject/OpenLogic`, कमिट
[`9620cc73f9c8e0ad003c514a5d3748f29611c4c0`](https://github.com/OpenLogicProject/OpenLogic/tree/9620cc73f9c8e0ad003c514a5d3748f29611c4c0)।
उस स्रोत की सभी 722 सामग्री-TeX फ़ाइलें (अध्यायों को जोड़ने वाली फ़ाइलों सहित) अनूदित हैं और पुस्तक में सम्मिलित हैं।

जाँचें: हर स्रोत-फ़ाइल का पुस्तक में सम्मिलन, फ़ाइलों के SHA-256 हैश, संकलन, आंतरिक संदर्भ, फ़ॉन्ट और PDF से हिंदी
पाठ का निष्कर्षण। HI-OLP-PUB-0008 की PDF के 975 में से 28 पृष्ठ 300 dpi पर देखकर जाँचे गए। पुनर्निर्मित सामग्री में अनुवाद करने वाले मॉडल ने
स्रोत और अनुवाद को फिर से पढ़ा और सूत्रों का अक्षरशः मिलान किया; इसमें मिली त्रुटियाँ, जैसे गणित के सीमांकक, मैक्रो,
पुराने संदर्भ और अंग्रेज़ी में रह गए तीन नियम-परिचय, ठीक की गईं। पूरा विवरण
[`evidence/reconciliation/ACCEPTANCE.json`](evidence/reconciliation/ACCEPTANCE.json) में है।

**अद्यतन, 30 नवंबर 2026 (HI-OLP-PUB-0011):** अंग्रेज़ी स्रोत के बाद के परिवर्तन, कमिट [2e19d095](https://github.com/OpenLogicProject/OpenLogic/tree/2e19d0957dca5effe1e739efb13018573bbc41ce) तक, और अंग्रेज़ी पाठ के 154 सुधार, जो 29 नवंबर 2026 को मूल परियोजना को प्रस्तावित किए गए, हिंदी पाठ में लाए गए; 481 फ़ाइलें बदलीं। यह स्थानांतरण भी AI ने किया (GPT-6.0 Astra, ChatGPT Pro मोड); एकीकरण, संकलन और जाँच Claude Opus 5.5 (effort max) ने की। पूरा अभिलेख: [`evidence/sync-20261130/`](evidence/sync-20261130/README.md)। HI-OLP-PUB-0011 में अंग्रेज़ी पाठ की छह पुरानी त्रुटियाँ भी, जो मूल परियोजना में ठीक की गईं, हिंदी में ठीक की गई हैं ([`ENGLISH_ERRATA_CARRIED.tsv`](evidence/sync-20261130/ENGLISH_ERRATA_CARRIED.tsv))।

## स्थिति

अनुवाद पूरा है। किसी मानव विशेषज्ञ ने अभी इसकी समीक्षा नहीं की है, इसलिए त्रुटियाँ रह सकती हैं। सुधार और सुझाव
[इस रिपॉज़िटरी के issues पृष्ठ](https://github.com/KokunoYumeto/open-logic-hi/issues) पर भेजें।

## सामग्री और कहाँ से शुरू करें

पुस्तक सहज समुच्चय सिद्धांत (समुच्चय, संबंध और फलन) से शुरू होती है और प्रतिज्ञप्ति तर्कशास्त्र, प्रथम-क्रम
तर्कशास्त्र, निदर्श सिद्धांत, गणनीयता, ट्यूरिंग मशीनें, अपूर्णता, द्वितीय-कोटि तर्कशास्त्र, लैम्ब्डा कलन, बहुमूल्य
तर्कशास्त्र, मोडल तर्कशास्त्र, अंतःप्रज्ञावादी तर्कशास्त्र, प्रतितथ्यात्मक सशर्त और समुच्चय सिद्धांत तक जाती है; विधियों
और इतिहास पर भी भाग हैं। परिभाषाएँ, प्रमेय, प्रमाण, उदाहरण और अभ्यास-प्रश्न पाठ का हिस्सा हैं। मूल स्रोत में जो
प्रमाण प्रयोगात्मक या अधूरे चिह्नित हैं, वे अनुवाद में भी वैसे ही चिह्नित हैं। जिन चार वैकल्पिक अध्यायों के खंड समान
हैं, उनके खंड पुस्तक में एक ही बार छपे हैं।

- **पुस्तक (PDF):** `00_OpenLogic_hi-Deva-IN_reader.pdf`, ऊपर की कड़ी से या [`reader/`](reader/) फ़ोल्डर से।
  रिलीज़ HI-OLP-PUB-0011 में 30 नवंबर 2026 के अद्यतन वाली PDF है, अंग्रेज़ी पाठ की छह पुरानी त्रुटियों के सुधार के साथ (HI-OLP-PUB-0010 में ये सुधार नहीं हैं; HI-OLP-PUB-0009 में एक अनुच्छेद छूटा था); HI-OLP-PUB-0006, 0007 और 0008 में उससे पहले की PDF
  है; उनसे पहले की रिलीज़ें पुराने संस्करण हैं।
- **LaTeX स्रोत:** [`./`](./), मुख्य फ़ाइल `open-logic-complete-hi-reconciled.tex`।
  अध्याय `content/` में मूल स्रोत की ही फ़ोल्डर-संरचना में हैं; ग्रंथसूची [`source/bib/`](source/bib/) में है।
- **संकलन:** PowerShell में `powershell -File build/build.ps1` चलाएँ (MiKTeX/XeLaTeX और latexmk आवश्यक); PDF
  `build/replay/` में बनती है। रिलीज़ की ZIP फ़ाइल में स्थिर अंग्रेज़ी स्रोत, हिंदी TeX, फ़ॉन्ट, शब्दावली,
  निर्णय-अभिलेख, निर्माण और जाँच के अभिलेख तथा पुराने संस्करणों का इतिहास है।
- **अनुवाद-निर्णय:** [`terminology/START_HERE.md`](terminology/START_HERE.md) से शुरू करें।
  [`TRANSLATION_DECISIONS_FULL.md`](terminology/TRANSLATION_DECISIONS_FULL.md) में 400 सार्थक निर्णय हैं: 357
  शब्दावली के, 40 अनुवाद या अक्षर-संयोजन के सुधार और 3 साझा विन्यास के।
  [`PRIORITY_REVIEW.md`](terminology/PRIORITY_REVIEW.md) में सबसे पहले जाँचने योग्य 270 मामले (P1/P2) हैं, जिनमें
  सभी 20 अस्थायी पद शामिल हैं। रिलीज़ HI-OLP-PUB-0008 में `DECISION_OCCURRENCES.csv` (पुस्तक में हर प्रयोग की एक
  पंक्ति, और जिन 38 पदों का पुस्तक में प्रयोग नहीं हुआ उनकी शब्दावली-पंक्तियाँ; कुल 26,942) और `DECISIONS.json`
  (यही सामग्री मशीन-पठनीय रूप में) भी हैं; इनकी पृष्ठ-संख्याएँ HI-OLP-PUB-0008 की PDF की हैं।
- **जाँच-अभिलेख:** [`evidence/`](evidence/); वर्तमान अभिलेख [`evidence/reconciliation/`](evidence/reconciliation/) में हैं।

## स्रोत और श्रेय

- मूल कृति: *Open Logic Text*, [Open Logic Project](https://openlogicproject.org/) और उसके
  [योगदानकर्ता](https://openlogicproject.org/people/)। स्रोत:
  [`OpenLogicProject/OpenLogic`](https://github.com/OpenLogicProject/OpenLogic), कमिट
  `9620cc73f9c8e0ad003c514a5d3748f29611c4c0`, tree `f67757bb9305b173634082ab4cefd5601a707a34`। मूल परियोजना की
  सूचनाएँ [`source/locale/hi/README.md`](source/locale/hi/README.md) में यथावत हैं।
- पारिभाषिक शब्दों के स्रोत, जैसे वैज्ञानिक तथा तकनीकी शब्दावली आयोग (CSTT) की गणित-शब्दावलियाँ:
  [`terminology/SOURCE_NOTES.md`](terminology/SOURCE_NOTES.md)।
- फ़ॉन्ट: Noto Serif Devanagari, SIL Open Font License के अधीन ([`OFL.txt`](fonts/OFL.txt))।
- यह स्वतंत्र अनुवाद है; Open Logic Project के अनुमोदन का दावा नहीं किया जाता।
  [अन्य भाषाओं के Open Logic संस्करण](https://kokunoyumeto.github.io/OpenLogic-translations/#openlogic-hi)।

## अनुज्ञप्ति

मूल *Open Logic Text* और यह हिंदी अनुवाद [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSES/OPEN_LOGIC_CC_BY_4.0.md)
के अधीन हैं; फ़ॉन्ट और अलग से चिह्नित अन्य सामग्री पर उनकी अपनी शर्तें लागू होती हैं।

## संकलन और सुधार

इस रिपॉज़िटरी को OpenLogic के locale/hi में क्लोन करें। नीचे दिए आदेश पूरा पाठ, डिबग संस्करण और एक अध्याय संकलित करते हैं। content/ की फ़ाइलों में सुधार के लिए पुल अनुरोध भेजें। शब्दावली TERMS.tsv में है; “शब्द X का अनुवाद Y होना चाहिए” शीर्षक से सुझाव भी दे सकते हैं।

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

