# Open Logic — हिन्दी

## संकलन और सुधार

इस रिपॉज़िटरी को OpenLogic के locale/hi में क्लोन करें। नीचे दिए आदेश पूरा पाठ, डिबग संस्करण और एक अध्याय संकलित करते हैं। content/ की फ़ाइलों में सुधार के लिए पुल अनुरोध भेजें। शब्दावली TERMS.tsv में है; “शब्द X का अनुवाद Y होना चाहिए” शीर्षक से सुझाव भी दे सकते हैं।

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```


# Open Logic — Hindi

Check out upstream OpenLogic at `a699128f`, then clone this repository as `OpenLogic/locale/hi`. Start the following commands in `locale/hi`. The root `latexmkrc` selects xelatex; a command started in a content subdirectory names its engine explicitly. Install TeX Live with the packages and fonts in BUILD.md.

```sh
latexmk open-logic-complete
latexmk open-logic-debug
cd content/sets-functions-relations/sets
latexmk -xelatex sets
latexmk -xelatex basics
```

Use the corresponding filename for any part, chapter, or standalone section. The files in `include/` are templates loaded by content files.

Send a pull request changing a file under `content/`. For a terminology correction, consult `TERMS.tsv`, identify the token and its `set_in` location, and open an issue saying “term X should be translated as Y”. `STATUS.tsv` records the source revision and hashes. The accepted English is `a699128f273f258ed289b7219c29db3a037c4877`. The retained proposed corrections under upstream review are listed individually in [PROPOSED_CORRECTIONS_CARRIED.tsv](PROPOSED_CORRECTIONS_CARRIED.tsv).

The original credits and licenses remain in this repository. This migration and its added documentation are AI-produced by GPT-6 Astra (ChatGPT Pro mode). No human review is claimed.

## Provenance and earlier instructions

The supplied release instructions and credits are preserved byte for byte:

- [README.md](edition/README.original.md)

The commands above use the current common layout. Historical release and packaging commands remain in those linked originals.

[Contribution guide](CONTRIBUTING.md) · [Terminology](TERMS.tsv) · [Source status](STATUS.tsv) · [Exact migration record](README_MIGRATION.json)

[Published editions](EDITIONS.tsv)

[CITATION.cff](CITATION.cff)

[Earlier migrated README, preserved exactly](edition/README.before-instruction-migration.md)

This documentation was finalized by GPT-6 Astra (ChatGPT Pro mode) in OLP_WHOLE_FINISH. AI-produced; no human review is claimed. New documentation: CC BY 4.0.


## आउटपुट फ़ाइलें / Output filenames (26.12)

- `open-logic-complete-hi.pdf`
- `open-logic-debug-hi.pdf`

The source filenames stay unchanged. `latexmk` writes `<source>-hi.pdf`, including commands run in `content/`. The matching auxiliary files use the same suffix. Each driver supplies its original basename as `\oljobname`, so the complete-text tags are loaded.


## श्रेय और वर्तमान स्रोत / Credits and current source

हिंदी अनुवाद और अक्षर-संयोजन: OpenAI Codex — GPT-5.6 Sol (Ultra), जैसा इस हिंदी संस्करण के अपने मूल README और HI-OLP-PUB-0011 तथा HI-OLP-PUB-0012 के प्रकाशन-अभिलेखों में दर्ज है। 30 नवंबर का स्रोत-सामंजस्य: GPT-6.0 Astra (ChatGPT Pro mode); उसका एकीकरण, संकलन, जाँच और प्रकाशन: Claude Opus 5.5 (Anthropic) at effort max। 26.12 में स्थानांतरण: GPT-6 Astra (ChatGPT Pro mode); उसका एकीकरण और प्रकाशन: Claude Opus 5.5 (Anthropic) at effort max। वर्तमान a699128f अद्यतन, जाँच और स्थानीय प्रकाशन-पैकेज: GPT-6 Astra (ChatGPT Pro mode)।

Original Hindi translation and typesetting: OpenAI Codex — GPT-5.6 Sol (Ultra), as recorded in this edition's own original README and releases HI-OLP-PUB-0011 and HI-OLP-PUB-0012. The 30 November synchronization was prepared by GPT-6.0 Astra (ChatGPT Pro mode), with integration, build checks and publication by Claude Opus 5.5 (Anthropic) at effort max. The 26.12 migration was prepared by GPT-6 Astra (ChatGPT Pro mode), with integration and publication by Claude Opus 5.5 (Anthropic) at effort max. The present a699128f update, checks and local release package are by GPT-6 Astra (ChatGPT Pro mode).

Sources: [the edition's original README](edition/README.original.md), [HI-OLP-PUB-0011](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/HI-OLP-PUB-0011), and [HI-OLP-PUB-0012](https://github.com/KokunoYumeto/open-logic-hi/releases/tag/HI-OLP-PUB-0012). The original textbook is by the Open Logic Project and its contributors. Its notices and the preserved release records remain intact. No human expert review is claimed.
