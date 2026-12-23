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
