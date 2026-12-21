# अनुक्रम, प्रमाण, प्रकार

_अनुक्रम, प्रमाण, प्रकार_ प्रमाण सिद्धांत की पाठ्यपुस्तक
_[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_
का हिंदी अनुवाद है, जो Open Logic Project पर आधारित है। मूल पुस्तक अभी बहुत हद तक
निर्माणाधीन है।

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
- `locale/hi/textbooks/sequents-proofs-types/` में
  `latexmk -r ../../latexmkrc spt-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/sequents-proofs-types
latexmk -r ../../latexmkrc spt-screen.tex
```

`spt-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`spt-screen-hi.pdf`)
तैयार करती है, और `spt-print.tex` मुद्रण के लिए श्वेत-श्याम संस्करण
(`spt-print-hi.pdf`, बिना आवरण के)। दोनों `spt.tex` को लोड करती हैं, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[रिचर्ड ज़ैक](https://richardzach.org/) की
_[Sequents, Proofs, Types](https://builds.openlogicproject.org/textbooks/sequents-proofs-types/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी अनुज्ञप्ति के अधीन है।

---
title: 'अनुक्रम, प्रमाण, प्रकार: प्रमाण सिद्धांत का एक मुक्त परिचय'
lang: hi
author:
- Open Logic Project
description: |
  प्रमाण सिद्धांत की पाठ्यपुस्तक Sequents, Proofs, Types का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद, जो Open Logic Project पर आधारित है
---
