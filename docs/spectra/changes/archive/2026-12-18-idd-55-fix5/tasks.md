## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns": quoting problems name the column (`spec-example: live-check-record / quoting and its outcomes`, `spec-example: live-check-record / a problem after a quoted line break names the physical line`), a header name with a line break (`spec-example: live-check-record / header rows and their outcomes`), exact line numbers (`spec-example: live-check-record / tie and placeholder problems through the whole record`), the @ check on a row of the wrong width, and the redaction test requiring a problem; verification: they fail on the round-5 checker.
- [x] 1.2 Test for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with `Mail 17.0; app 6.0.0 (abc1234)`); verification: it fails on the round-5 checker.
- [x] 1.3 Test for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has three parts`) and the table helper on a table without leading pipes; verification: they fail on the round-5 files.

## 2. Checker and skill

- [x] 2.1 [after: 1.2] Fix the reference checker: operating-system list, quoting problems by column, header control characters, @ check on wrong-width rows, the table helper; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.3] Update plugins/live-checks/skills/live-checks/SKILL.md: the operating-system list in the environment cell and setup step 2, the three-part checklist, the backfilled moment and the one-record exception, and the outcome prepared for the tracking issue; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
