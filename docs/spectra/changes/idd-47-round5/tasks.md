## 1. Tests (written first)

- [ ] 1.1 For the requirement "Practice 9 says one skill does one kind of action", Examples "item 10, the audit question and rule 5 state one action per skill", "item 10 keeps six settled cases and the readings apart" and "edits of item 10 that the structure check reports": the pins follow the new first mention, keeping the drafter for the later mentions, and the files row, which ends the files row with a sentence of its own; the rejected wordings gain the replaced first mention, rejecting the replaced first mention as one exact phrase. Verified by the suite failing on the text at the start of this change (log kept outside the repository) and passing after 2.1.

## 2. Text

- [ ] 2.1 Item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md says "The person who drafted the plan that was put to the owner wrote that table", keeps "the drafter's readings" for the two later mentions, and states the files row as "including a check the worked-case records call 「引用方向」 ("direction of references"). Those records do not say which references it checks or which way they must point." Verified by test 1.1 and by the Practice 9 scope and citation checks passing.

## 3. Whole suite

- [ ] 3.1 Both suites pass; the delta, generated from the main specification by a script whose replacements each match exactly once, differs from the main specification only in the four lines named in the design; the phrases quoted in the delta's Examples equal the test constants and the skill text; and the structure check reports every edit in the delta's table. Verified by the last lines of both runs and a comparison script kept outside the repository.
