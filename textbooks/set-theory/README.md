# समुच्चय सिद्धांत: एक मुक्त परिचय

_समुच्चय सिद्धांत: एक मुक्त परिचय_ टिम बटन की पाठ्यपुस्तक
_[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_ का हिंदी अनुवाद है,
जो समुच्चय सिद्धांत के दर्शन का एक संक्षिप्त परिचय है। यह उन विद्यार्थियों के लिए
लिखी गई है जिनकी तर्कशास्त्र में थोड़ी पृष्ठभूमि है और जिन्हें कुछ हाई स्कूल गणित
आता है। इसका अधिकांश पाठ टिम बटन की _Open Set Theory_ से आता है। इस पुस्तक के अंत
तक, इसे पढ़ने वाले विद्यार्थियों को शायद इनका कुछ बोध हो जाए: समुच्चय सिद्धांत
क्यों अस्तित्व में आया; गणित के बड़े भागों को समुच्चय सिद्धांत + अंकगणित में कैसे
अपचयित किया जाए; अंकगणित को समुच्चय सिद्धांत के भीतर कैसे अंतर्निहित किया जाए;
समुच्चय की संचयी-पुनरावर्ती अवधारणा का क्या अर्थ है; और ZFC के अभिगृहीतों का
औचित्य सिद्ध करने का प्रयास कोई कैसे कर सकता है।

यह अनुवाद कृत्रिम बुद्धिमत्ता ने किया है और किसी मनुष्य ने इसकी समीक्षा नहीं की
है। इस पुस्तक के अपने पाठों (प्रस्तावना, भागों के परिचय, और भागों तथा
अध्यायों के शीर्षक) का अनुवाद Claude Opus 5.5 (Anthropic) ने प्रयास स्तर xhigh पर किया है; अध्याय [Open Logic Project के हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi)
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
- `locale/hi/textbooks/set-theory/` में
  `latexmk -r ../../latexmkrc settheory-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`settheory-screen-hi.pdf`)
तैयार करती है। यह `settheory.tex` को लोड करती है, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[टिम बटन](http://nottub.com/) की
_[Set Theory](https://st.openlogicproject.org/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी अनुज्ञप्ति के अधीन है।

---
title: 'समुच्चय सिद्धांत: एक मुक्त परिचय'
lang: hi
author:
- Tim Button
- Open Logic Project
description: |
  टिम बटन की समुच्चय सिद्धांत और उसके दर्शन की मुक्त पाठ्यपुस्तक Set Theory का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद
---
