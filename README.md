# Open Logic Text: हिंदी अनुवाद

यह [Open Logic Text](https://openlogicproject.org/) का हिंदी अनुवाद है। मूल पाठ तर्कशास्त्र की मुक्त और मॉड्यूलर पुस्तक है; यह उन विद्यार्थियों के लिए है जो आकारिक तर्कशास्त्र का आरंभिक पाठ्यक्रम पढ़ चुके हैं। विषय: समुच्चय, संबंध और फलन; प्रतिज्ञप्ति तर्कशास्त्र और प्रथम-कोटि तर्कशास्त्र; निदर्श सिद्धांत; संगणनीयता; ट्यूरिंग मशीनें; अपूर्णता; द्वितीय-कोटि तर्कशास्त्र; लैम्ब्डा कलन; बहुमूल्य, मोडल और अंतःप्रज्ञावादी तर्कशास्त्र तथा प्रतितथ्यात्मक सशर्त; प्रमाण सिद्धांत; समुच्चय सिद्धांत; प्रमाण की विधियाँ और तर्कशास्त्र का इतिहास।

**[संपूर्ण पाठ डाउनलोड करें (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/open-logic-complete-hi.pdf)**

यही किताब बोलचाल की हिंदी में भी है: https://github.com/KokunoYumeto/OpenLogic-hi-bolchal

**पाठ्यपुस्तकें:**

- _[समुच्चय, तर्कशास्त्र, संगणना](textbooks/sets-logic-computation)_, रिचर्ड ज़ैक की _Sets, Logic, Computation_ का अनुवाद: [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-print-cover-hi.pdf)।
- _[अपूर्णता और संगणनीयता](textbooks/incompleteness-computability)_ (_Incompleteness and Computability_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/ic-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/ic-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/ic-print-cover-hi.pdf)।
- _[बॉक्स और डायमंड](textbooks/boxes-and-diamonds)_ (_Boxes and Diamonds_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/bd-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/bd-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/bd-print-cover-hi.pdf)।
- _[समुच्चय सिद्धांत: एक मुक्त परिचय](textbooks/set-theory)_ (_Set Theory: An Open Introduction_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/settheory-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/settheory-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/settheory-print-cover-hi.pdf)।
- _[मध्यवर्ती तर्कशास्त्र](textbooks/intermediate-logic)_ (_Intermediate Logic_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/il-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/il-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/il-print-cover-hi.pdf)।
- _[क्या हो यदि?](textbooks/what-if)_ (_What If?_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/wi-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/wi-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/wi-print-cover-hi.pdf)।
- _[अनुक्रम, प्रमाण, प्रकार](textbooks/sequents-proofs-types)_ (_Sequents, Proofs, Types_): [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/spt-screen-hi.pdf), [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/spt-print-hi.pdf), [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/spt-print-cover-hi.pdf)।

## संकलन

इस रिपॉज़िटरी की व्यवस्था OpenLogic के स्थानीयकरणों जैसी है ([LOCALIZATION.md](https://github.com/OpenLogicProject/OpenLogic/blob/master/locale/LOCALIZATION.md)): इसे OpenLogic की रिपॉज़िटरी के भीतर `locale/hi` के रूप में क्लोन करें। XeLaTeX और latexmk वाला नया TeX वितरण चाहिए। `latexmkrc` फ़ाइल XeLaTeX चुनती है और PDF के नाम में `-hi` जोड़ती है। देवनागरी के फ़ॉन्ट `fonts/` में हैं।

```sh
git clone https://github.com/OpenLogicProject/OpenLogic
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/photos
git clone https://github.com/OpenLogicProject/portraits
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi hi
cd hi
latexmk open-logic-complete
cd content/first-order-logic/completeness
latexmk -r ../../../latexmkrc completeness
```

अंतिम दो पंक्तियाँ एक अध्याय का संकलन करती हैं। अनुभाग या भाग का संकलन भी इसी तरह होता है।

*In English:* this repository has the layout of an OpenLogic localization. Clone it as `locale/hi` of an OpenLogic checkout and run `latexmk` (XeLaTeX) as above, on the complete text or on any section, chapter or part. It compiles with the version of OpenLogic that uses `cleveref` and with the one that uses `zref-clever`. Corrections are welcome as pull requests to the files in `content/`, or as remarks on a term (“X should be translated as Y”) in an issue.

## सुधार

पाठ के सुधार `content/` की फ़ाइलों पर *pull request* के रूप में भेजें। यदि किसी शब्द का दूसरा अनुवाद होना चाहिए, तो *issue* खोलें: “X का अनुवाद Y होना चाहिए”। पारिभाषिक शब्द `open-logic-config.sty` और [TERMS.tsv](TERMS.tsv) में हैं।

## श्रेय और लाइसेंस

मूल पाठ [Open Logic Project](https://openlogicproject.org/) और उसके योगदानकर्ताओं की कृति है। हर भाग का स्रोत `content/` की फ़ाइलों में दिया है।

अनुवाद, पुनरीक्षण और अक्षर-संयोजन कृत्रिम बुद्धिमत्ता ने किया है (KokunoYumeto संग्रह); किसी मनुष्य ने इसकी समीक्षा नहीं की है। अनुवाद: OpenAI Codex, GPT-5.6 Sol (Ultra)। दिसंबर 2026 के अंग्रेज़ी पाठ से मिलान: GPT-6 Astra (ChatGPT का Pro मोड)। वर्तमान व्यवस्था: Claude Opus 5.5 (Anthropic, effort max)। पहले के संस्करण, उनकी टिप्पणियाँ और अभिलेख [archive/edition-2026-12](https://github.com/KokunoYumeto/open-logic-hi/tree/archive/edition-2026-12) शाखा और [प्रकाशनों](https://github.com/KokunoYumeto/open-logic-hi/releases) में हैं। 21 दिसंबर 2026 को Gemini 4 Neon (Google, effort extra high) ने अनुवाद की अंग्रेज़ी पाठ (संशोधन `0c87d6b9`) से तुलना की और अंग्रेज़ी पाठ के लिए हमारे प्रस्तावित सुधार अनुवाद से हटा दिए, जिससे अनुवाद फिर से अंग्रेज़ी पाठ का अनुसरण करता है; Claude Opus 5.5 (Anthropic, effort max) ने इसकी जाँच की और इसे मिलाया। 22 दिसंबर 2026 को Claude Opus 5.5 (Anthropic, effort xhigh) ने हर फ़ाइल को Richard Zach के अंग्रेज़ी पाठ (संशोधन `e96cf52b`) से वाक्य-दर-वाक्य और सूत्र-दर-सूत्र मिलाकर पढ़ा; इससे हुए बदलाव [records](https://github.com/KokunoYumeto/open-logic-hi/tree/main/records) में दर्ज हैं। 23 दिसंबर 2026 को Claude Opus 5.5 (Anthropic, effort xhigh) ने पारिभाषिक शब्दों को एकरूप किया: अंग्रेज़ी के हर अर्थ के लिए एक ही रूप, उस कृति के हवाले के साथ जिससे वह रूप लिया गया; यह भी records में दर्ज है। उसी दिन बाद में Claude Opus 5.5 (Anthropic, effort max) ने Richard Zach द्वारा अभी-अभी अपने पाठ में शामिल किए गए सुधार #478, #471, #500 और #474 (संशोधन `1e06e297`) अनुवाद में जोड़े; #474 में बदले हुए सूत्र एक प्रोग्राम ने उनके पाठ से लिए, और जहाँ उनके शब्द बदले, वहाँ के वाक्य Claude Opus 5.5 (Anthropic, effort xhigh) ने अनूदित किए। 24 दिसंबर 2026 को Claude Opus 5.6 (Anthropic, effort max) ने वे स्थान ठीक किए जहाँ शब्द-कोड बहुवचन का ग़लत कारक-रूप छापते थे; यह भी records में दर्ज है।

यह पाठ [क्रिएटिव कॉमन्स एट्रिब्यूशन 4.0 अंतरराष्ट्रीय लाइसेंस](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन है। [चित्रों](https://github.com/OpenLogicProject/photos) की अपनी शर्तें हैं, जो पुस्तक के अंत में चित्र-श्रेय में दी गई हैं। फ़ॉन्ट SIL Open Font License के अधीन हैं (`fonts/OFL.txt`)।

[अन्य अनुवाद](https://kokunoyumeto.github.io/OpenLogic-translations/)
