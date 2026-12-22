# समुच्चय, तर्कशास्त्र, संगणना

[![समुच्चय, तर्कशास्त्र, संगणना](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-hi.png)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-screen-hi.pdf)

_समुच्चय, तर्कशास्त्र, संगणना_ रिचर्ड ज़ैक की अधितर्कशास्त्र की परिचयात्मक
पाठ्यपुस्तक _[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
का हिंदी अनुवाद है। इसमें अनौपचारिक समुच्चय सिद्धांत, प्रथम-क्रम तर्कशास्त्र,
अनुक्रम-कलन और स्वाभाविक निगमन, पूर्णता, संहतता और लोवेनहाइम--स्कोलेम प्रमेय,
ट्यूरिंग मशीनें, तथा विराम समस्या और प्रथम-क्रम तर्कशास्त्र की अनिर्णेयता
सम्मिलित हैं। यह उन स्नातक विद्यार्थियों के लिए तैयार की गई है जिनकी औपचारिक
तर्कशास्त्र में कुछ पृष्ठभूमि हो, उदाहरण के लिए जैसी
_[forall x](https://forallx.openlogicproject.org)_ में पढ़ाई जाती है।

- [स्क्रीन संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-screen-hi.pdf)
- [मुद्रण संस्करण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-print-hi.pdf)
- [आवरण (PDF)](https://github.com/KokunoYumeto/open-logic-hi/releases/latest/download/slc-print-cover-hi.pdf)

यह अनुवाद कृत्रिम बुद्धिमत्ता ने किया है और किसी मनुष्य ने इसकी समीक्षा नहीं की
है। इस पुस्तक की प्रस्तावना, अध्यायों के सारांश और शब्दावली का अनुवाद Gemini 4
Neon (Google) ने अतिरिक्त उच्च प्रयास (extra high effort) पर किया है; अध्याय
[Open Logic Project के हिंदी अनुवाद](https://github.com/KokunoYumeto/open-logic-hi/blob/main/README.md) (KokunoYumeto संग्रह) से
लिए गए हैं, जिसके README में उनका अनुवाद करने वाले मॉडलों का उल्लेख है।

इस निर्देशिका में केवल इस पुस्तक की अपनी LaTeX फ़ाइलें और चित्र हैं। शेष सामग्री
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ और उसके
हिंदी अनुवाद में है।

संकलन करने के लिए:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) से _Open Logic Text_
  डाउनलोड करें, जिसमें [चित्र](https://github.com/OpenLogicProject/photos)
  `assets/photos` में और [रेखाचित्र](https://github.com/OpenLogicProject/portraits)
  `assets/portraits` में हों।
- हिंदी अनुवाद को उस प्रति के `locale/hi` के रूप में क्लोन करें।
- `locale/hi/textbooks/sets-logic-computation/` में
  `latexmk -r ../../latexmkrc slc-screen.tex`, या केवल `make` चलाएँ।

git के साथ:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/open-logic-hi.git hi
cd hi/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` स्क्रीन पर पढ़ने के लिए रंगीन संस्करण (`slc-screen-hi.pdf`)
तैयार करती है, और `slc-print.tex` मुद्रण के लिए श्वेत-श्याम संस्करण
(`slc-print-hi.pdf`)। दोनों `slc.tex` को लोड करती हैं, जिसमें मुख्य पुस्तक है;
यह बदले में `locale/hi/content/` से अनूदित पाठ सम्मिलित करती है।

[![क्रिएटिव कॉमन्स लाइसेंस](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.hi)

[रिचर्ड ज़ैक](https://richardzach.org/) की
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_,
[क्रिएटिव कॉमन्स नामोल्लेख 4.0 अंतरराष्ट्रीय
अनुज्ञप्ति](https://creativecommons.org/licenses/by/4.0/deed.hi) के अधीन
उपलब्ध है; यह अनुवाद भी इसी के अधीन है। आवरण और चित्रों के रेखाचित्र मैथ्यू
लीडबीटर द्वारा हैं, जो CC BY-NC 4.0 लाइसेंस के अधीन हैं; चित्रों की अपनी शर्तें
हैं, जो चित्र-श्रेय में दी गई हैं।

---
title: 'समुच्चय, तर्कशास्त्र, संगणना: अधितर्कशास्त्र का एक मुक्त परिचय'
lang: hi
author:
- Richard Zach
- Open Logic Project
description: |
  रिचर्ड ज़ैक की अधितर्कशास्त्र की मुक्त पाठ्यपुस्तक Sets, Logic, Computation का कृत्रिम बुद्धिमत्ता द्वारा किया गया हिंदी अनुवाद: प्रथम-क्रम तर्कशास्त्र का प्रमाण सिद्धांत और प्रतिरूप सिद्धांत, पूर्णता प्रमेय, ट्यूरिंग मशीनों द्वारा संगणनीयता, तथा प्रथम-क्रम तर्कशास्त्र की अनिर्णेयता
---
