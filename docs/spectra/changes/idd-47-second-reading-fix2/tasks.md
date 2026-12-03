## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action", Examples "item 10, the audit question and rule 5 state one action per skill", "item 10 keeps six settled cases and the readings apart", "a settled case indented with other white space is still counted" and "edits of item 10 that the structure check reports": the pins and absent phrases follow the new wording; the structure check requires the first point's ruling and limit, the two tables and the disclaimer in the readings, the whole third reading with the three examples after it, and the sentence on `batch` up to its period; edits (r) to (u) are added and (j) and (l) renamed; a U+2003 indentation is asserted to count; the docstring and the comment on `ITEM_10_ABSENT` are corrected. Verified by the tests failing on the text archived by idd-47-second-reading-fix1 (log kept in the scratch directory) and passing after 2.1.

## 2. Text

- [x] 2.1 Item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md states the first ruling on its case and the limit as an application of the criterion, names the division table apart from the names table, calls the separations and the grouping further applications that are the coordinator's readings, adds the check of the direction of references to the files row, and scopes the norms and personas point to the eighteen entries of the adopted plan. Verified by test 1.1 and by the Practice 9 scope and citation checks passing.

## 3. Whole suite

- [x] 3.1 Both suites pass, the phrases quoted in the delta's Examples equal the test constants and the skill text, and the structure check reports every edit in the delta's table. Verified by the last lines of both runs, the scratch comparison script and the scratch mutation report.
