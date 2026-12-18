## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / a repeated shared header still checks its cells`: agreeing repeated `result`, an empty repeated `when`) and "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes`: the issue names, one fractional digit, a build that is also an OS name); verification: they fail on the round-13 files.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has two parts`), and for the table and guard-text helpers; verification: the new checks fail on the round-13 files.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker and the test helpers; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.2] Update SKILL.md: the public-log definition and the issue names; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
