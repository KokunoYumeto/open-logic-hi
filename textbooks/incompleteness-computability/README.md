# अपूर्णता और संगणनीयता

_अपूर्णता और संगणनीयता_ रिचर्ड ज़ैक की ग्योडेल (Gödel) के अपूर्णता प्रमेयों और
संगणनीयता सिद्धांत की पाठ्यपुस्तक
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ का हिंदी अनुवाद है,
जो कैलगरी के Logic III पाठ्यक्रम के लिए Open Logic Project के आधार पर तैयार की गई
थी। इसमें पुनरावर्ती फलन सिद्धांत, वाक्यविन्यास का अंकगणितीकरण, प्रथम और द्वितीय
अपूर्णता प्रमेय, अंकगणित के प्रतिरूप, द्वितीय-कोटि तर्कशास्त्र, और लैम्ब्डा कलन
सम्मिलित हैं।

यह अनुवाद कृत्रिम बुद्धिमत्ता ने किया है और किसी मनुष्य ने इसकी समीक्षा नहीं की
है। इस पुस्तक के अपने पाठों (प्रस्तावना, अध्यायों के सारांश, और पुस्तक
के अपने खंड और अध्याय) का अनुवाद Claude Opus 5.5 (Anthropic) ने प्रयास स्तर xhigh पर किया है; अध्याय [Open Logic Project के हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi)
(KokunoYumeto संग्रह) से लिए गए हैं, जिसके README में उनका अनुवाद करने वाले मॉडलों का उल्लेख है।

इस निर्देशिका में केवल इस पुस्तक की अपनी LaTeX फ़ाइलें हैं। शेष सामग्री
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ और उसके
[हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi) में है।

संकलन करने के लिए:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) से _Open Logic Text_
  डाउनलोड करें, जिसमें [चित्र](https://github.com/OpenLogicProject/photos)
  `assets/photos` में और [रेखाचित्र](https://github.com/OpenLogicProject/portraits)
  `assets/portraits` में हों।
- हिंदी अनुवाद को उस प्रति के `locale/hi` के रूप में क्लोन करें।
- `locale/hi/textbooks/incompleteness-computability/` में
  `latexmk -r ../../latexmkrc ic-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`ic-screen-hi.pdf`)
तैयार करती है, और `ic-print.tex` मुद्रण के लिए श्वेत-श्याम संस्करण
(`ic-print-hi.pdf`, बिना आवरण के)। दोनों `ic.tex` को लोड करती हैं, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[रिचर्ड ज़ैक](https://richardzach.org/) की
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी अनुज्ञप्ति के अधीन है।

---
title: 'अपूर्णता और संगणनीयता: ग्योडेल (Gödel) के अपूर्णता प्रमेयों का एक मुक्त परिचय'
lang: hi
author:
- Richard Zach
- Open Logic Project
description: |
  रिचर्ड ज़ैक की मुक्त पाठ्यपुस्तक Incompleteness and Computability का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद: पुनरावर्ती फलन सिद्धांत, ग्योडेल (Gödel) का अपूर्णता प्रमेय, अंकगणित के प्रतिरूप, द्वितीय-कोटि तर्कशास्त्र, और लैम्ब्डा कलन
---
