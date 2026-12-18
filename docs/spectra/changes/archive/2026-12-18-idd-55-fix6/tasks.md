## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / header rows and their outcomes` with U+2028), the @ check beyond the header width and after a header problem, and column numbers after a header quoting problem; verification: they fail on the round-6 checker.
- [x] 1.2 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with `+0800` and the basic format; `spec-example: live-check-record / the build component is the project's` with the Linux record); verification: the record test fails on the round-6 checker.
- [x] 1.3 Test for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has three parts` with "is not written" and "when there is one"); verification: it fails on the round-6 skill.

## 2. Checker and skill

- [x] 2.1 [after: 1.2] Fix the reference checker: operating-system list through the whole-record check, @ beyond width and after header problems, column numbers after a header quoting problem, Unicode categories Cc, Zl and Zp in header names; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.3] Update plugins/live-checks/skills/live-checks/SKILL.md: untimed backfilled runs go to the tracking issue, remove the record-moment fallback and the merged row, backfill may add the issue, `when` with a colon offset, the public link when there is one; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
