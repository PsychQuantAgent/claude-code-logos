## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / header rows and their outcomes` with an empty name, `spec-example: live-check-record / a header problem does not stop the cell checks`, `spec-example: live-check-record / a quoted header line break read through the parser`); verification: they fail on the round-7 checker.
- [x] 1.2 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with `.5`, `0.5` and a leap second); verification: pytest passes and the rows match the spec.
- [x] 1.3 Tests for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has three parts` with the new phrases), "The skill states the generated-page rule and the project's guard test" (`spec-example: live-check-record / the skill names the guard checks`) and "The plugin states what it rests on and its testable claim" (`spec-example: live-check-record / the README row and the skill state the evidence and the claim`); verification: they fail on the round-7 skill.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker: empty header names, cell checks by column number after header or width problems, no evidence exemption without valid names; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.3] Update plugins/live-checks/skills/live-checks/SKILL.md: not run wording and caveat, issue as metadata, same-instant backfilled runs to the issue, unknown-now empty cells, private-log evidence for passed and failed, duration spelling, seconds, privacy of issue text, publishing as the user's decision, the testable claim; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
