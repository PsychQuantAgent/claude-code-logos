## 1. Tests (written first)

- [ ] 1.1 For the requirement "Practice 9 says one skill does one kind of action": the pin of the files row in plugins/skill-best-practices/tests/test_hooks.py follows the new second sentence, as in naming the records and the check in the files row; the cases of the Example "the rejected wordings leave accurate wording about the names table alone" gain the row for the replaced first mention, showing the replaced first mention in the rejected-wordings Example, and the row for an accurate sentence that contains a rejected wording, stating what literal matching means and showing it; and tests/test_spec_rejected_wordings.py reads the specification from the repository's own tests and requires the new sentence. Verified by a run on the text at the start of this change (log kept outside the repository) in which the pin of the files row and the specification test fail, while the two new rows already pass because they exercise the check, not the text.

## 2. Text

- [ ] 2.1 Item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md ends the files row with "Those worked-case records do not say which references that check covers or which way they must point." Verified by test 1.1 and by the structure check still reporting every edit of the Example "edits of item 10 that the structure check reports".

## 3. Whole suite

- [ ] 3.1 Before the archive, both suites pass except the specification test, which reads the main specification and can pass only once the archive applies the delta; the delta, generated from the main specification by a script whose replacements each match exactly once, differs from it only in the six lines and two rows named in the design, and its quoted phrases and table rows equal the test constants and the skill text. Verified by a comparison script kept outside the repository; after the archive and the restoring of the trace block, both suites pass in full.
