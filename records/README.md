# Records of the full reading

Every file of this edition (777 files) was read against Richard Zach's English (the master branch of OpenLogicProject/OpenLogic, e96cf52b), sentence by sentence and formula by formula, by Claude Opus 5.5 (Anthropic) at effort xhigh, from 2026-12-22 20:26 to 2026-12-22 23:19 UTC. The changes are in commit [`c13aee31`](https://github.com/KokunoYumeto/open-logic-hi/commit/c13aee31f5f9fabb0c02e3da6f0f5afb0b185d18) and later commits that name this reading. A row whose reason names another model was written by that model. The last 111 rows are a pass made by the same model after the reading, which ended at 23:41 UTC: "lemma" is now प्रमेयिका throughout, the term of the NCERT mathematics textbook for class 10 (chapter 1, section 1.2, "यूक्लिड विभाजन प्रमेयिका"), in place of four earlier renderings. They are counted in the kinds below (97 `term`, 14 `grammar`) and are in commit [`5e8d8677`](https://github.com/KokunoYumeto/open-logic-hi/commit/5e8d86773ba552aa9b9fee7554b5f25840ab4b9c).

- `full_reading_changes.tsv`: one row for each change: the file, the line, the kind of change, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `less` (41): words of his that had been dropped, put back;
  - `more` (30): words he does not have, taken out;
  - `meaning` (85): the meaning corrected;
  - `grammar` (88): the grammar corrected;
  - `term` (1,051): a term of the edition's glossary corrected;
  - `ours` (3): a correction of ours that his master does not have, taken out (it stays in our separate list of proposed corrections).
- `full_reading_ledger.tsv`: one row for each file read: its paragraphs, its changes and the places where his own text has a slip. A later row for the same file counts it again after a later change.

Where his own text has a slip (605 places), the edition keeps his reading. These places are reported to him separately and are not listed here.

## Term pass

After the full reading, each point of the edition's term list (one sense of his English written in more than one way) was decided by Claude Opus 5.5 (Anthropic) at effort xhigh on 23 December 2026: one form for each sense, read at every place against his English, with the source the form is taken from. The changes are in the commit that adds these files.

- `term_pass_decisions.tsv`: one row for each decision (21 rows; a point with several senses has a row for each): the sense of his English, the forms the edition had, the decision, the reason, the source and the places changed.
- `term_pass_changes.tsv`: one row for each change (712 rows, in 170 files): the file, the line, the kind, the text before and after, and the reason, which quotes his English at that place. The kinds:
  - `term` (711): a term set to the form decided for its sense;
  - `grammar` (1): the grammar around a changed term corrected.
- 17 of the rows (photo credits, guide pages, keywords of the PDFs, and places the pass had not reached) were written by Claude Opus 5.5 at effort max, which gave those places the forms decided in the pass; their reasons say so.
- `TERMS.tsv` (in the top folder) has a column `source`: for each row the work its form is taken from, or `ours` where no source was found.

## Case forms

In the text the terms are tokens (`!!{formula}s` and so on), which print the word that the configuration sets. The plural tokens print one form, either the one before a postposition (सूत्रों) or the one of the subject (व्युत्पत्तियाँ), and in 320 places the sentence needs the other. These places were corrected on 24 December 2026 by Claude Opus 5.6 (Anthropic) at effort max, with 15 headings, ten sentences that had the noun twice beside a reference, and the settings of *Sequents, Proofs, Types*, where "derivation" is now व्युत्पत्ति as in the complete text.

A second look on the same day, at the words beside the tokens and at the textbooks' own texts (introductions and summaries), gave 28 more places: a word in the wrong gender beside a token (ऐसी संरचना, but ऐसा सत्य-मूल्यांकन), four headings, three lists of symbols, and twelve plurals in the textbooks.

A comparison with the English, paragraph by paragraph, then gave 136 more places in 40 files: a singular token stood before a postposition where the English has the plural ("a set of sentences" was वाक्य का समुच्चय, now वाक्यों का समुच्चय), most of them in the chapters on incompleteness, on second-order logic and on the size of sets.

- `case_forms_changes.tsv`: one row for each place (531 rows): the file, the line, and the text before and after, with one word on each side.
