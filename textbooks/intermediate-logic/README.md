# मध्यवर्ती तर्कशास्त्र

_मध्यवर्ती तर्कशास्त्र_ माइकल हैलेट और रिचर्ड ज़ैक की पाठ्यपुस्तक
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ का
हिंदी अनुवाद है, जो मैकगिल विश्वविद्यालय के Intermediate Logic पाठ्यक्रम के लिए Open
Logic Project के आधार पर तैयार की गई थी। इसमें मूलभूत समुच्चय सिद्धांत,
प्रथम-क्रम तर्कशास्त्र, और ग्योडेल (Gödel) के अपूर्णता प्रमेय सम्मिलित हैं।

यह अनुवाद कृत्रिम बुद्धिमत्ता ने किया है और किसी मनुष्य ने इसकी समीक्षा नहीं की
है। इस पुस्तक के अपने पाठों (प्रस्तावना, सारांश 15 और 18, टार्स्की और लोब
(Löb) के प्रमेयों वाला खंड, तथा भागों और अध्यायों के शीर्षक) का अनुवाद Claude Opus 5.5 (Anthropic) ने प्रयास स्तर xhigh पर
किया है। अध्यायों के सारांश 1, 2, 3, 4, 6, 7, 8, 10, 11 और 12 _समुच्चय, तर्कशास्त्र,
संगणना_ के सारांश हैं, जिनका अनुवाद Gemini 4 Neon (Google) ने अतिरिक्त उच्च प्रयास
(extra high effort) पर किया है; सारांश 14, 16, 17 और 19, तथा अंकगणितीय सिद्धांतों में
व्युत्पत्तियों वाला परिशिष्ट, _अपूर्णता और संगणनीयता_ से हैं, जिनका अनुवाद Claude Opus 5.5 (Anthropic) ने प्रयास स्तर xhigh पर किया है।
अध्याय [Open Logic Project के हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi)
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
- `locale/hi/textbooks/intermediate-logic/` में
  `latexmk -r ../../latexmkrc il-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`il-screen-hi.pdf`)
तैयार करती है, और `il-print.tex` मुद्रण के लिए श्वेत-श्याम संस्करण
(`il-print-hi.pdf`, बिना आवरण के)। दोनों `il.tex` को लोड करती हैं, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[माइकल हैलेट](https://www.mcgill.ca/philosophy/michael-frank-hallett) और
[रिचर्ड ज़ैक](https://richardzach.org/) की
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी अनुज्ञप्ति के अधीन है।

---
title: 'मध्यवर्ती तर्कशास्त्र: एक मुक्त परिचय'
lang: hi
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  मूलभूत समुच्चय सिद्धांत, प्रथम-क्रम तर्कशास्त्र, और ग्योडेल (Gödel) के अपूर्णता प्रमेयों की मुक्त पाठ्यपुस्तक Intermediate Logic का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद
---
