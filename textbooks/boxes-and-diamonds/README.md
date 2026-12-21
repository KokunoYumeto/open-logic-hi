# बॉक्स और डायमंड

_बॉक्स और डायमंड_ रिचर्ड ज़ैक की मोडल तर्कशास्त्र और अन्य आशयात्मक तर्कशास्त्रों की
पाठ्यपुस्तक _[Boxes and Diamonds](https://bd.openlogicproject.org/)_ का हिंदी अनुवाद
है, जो Open Logic Project पर आधारित है। इसमें सामान्य मोडल तर्कशास्त्र, संबंधात्मक
अर्थविज्ञान, अभिगृहीतीय और सत्य-वृक्ष प्रमाण-तंत्र, अंतःप्रज्ञावादी तर्कशास्त्र, और
प्रतितथ्यात्मक सशर्त सम्मिलित हैं।

यह अनुवाद कृत्रिम बुद्धिमत्ता ने किया है और किसी मनुष्य ने इसकी समीक्षा नहीं की
है। इस पुस्तक के अपने पाठों (प्रस्तावना, परिचय, भागों और अध्यायों के
शीर्षक) का अनुवाद Claude Opus 5.5 (Anthropic) ने प्रयास स्तर xhigh पर किया है; अध्याय [Open Logic Project के हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi)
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
- `locale/hi/textbooks/boxes-and-diamonds/` में
  `latexmk -r ../../latexmkrc bd-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/boxes-and-diamonds
latexmk -r ../../latexmkrc bd-screen.tex
```

`bd-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`bd-screen-hi.pdf`)
तैयार करती है, और `bd-print.tex` मुद्रण के लिए श्वेत-श्याम संस्करण
(`bd-print-hi.pdf`, बिना आवरण के)। दोनों `bd.tex` को लोड करती हैं, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[रिचर्ड ज़ैक](https://richardzach.org/) की
_[Boxes and Diamonds](https://bd.openlogicproject.org/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी अनुज्ञप्ति के अधीन है।

---
title: 'बॉक्स और डायमंड: मोडल तर्कशास्त्र का एक मुक्त परिचय'
lang: hi
author:
- Richard Zach
- Open Logic Project
description: |
  रिचर्ड ज़ैक की मोडल तर्कशास्त्र और अन्य आशयात्मक तर्कशास्त्रों की मुक्त पाठ्यपुस्तक Boxes and Diamonds का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद
---
