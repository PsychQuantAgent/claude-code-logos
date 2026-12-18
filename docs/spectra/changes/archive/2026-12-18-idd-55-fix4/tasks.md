## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / header rows and their outcomes` with column numbers for duplicates, `spec-example: live-check-record / tie and placeholder problems through the whole record`) and a test that the main spec keeps the quoting examples under "Scenario: Quoting is checked"; verification: the header and whole-record tests fail on the round-4 checker.
- [x] 1.2 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes`: one-item environment, non-ASCII version, `#012`, a tab in a unit; `spec-example: live-check-record / the build component is the project's`); verification: they fail on the round-4 checker.
- [x] 1.3 Tests for "The result set is closed" (`spec-example: live-check-record / the skill's result table lists exactly the four values` with balanced backticks, and the same check for the column table) and "A check that has never run has an explicit not run row" (`spec-example: live-check-record / not run rows and their outcomes` with the unknown rows); verification: the unknown-row test fails on the round-4 checker.

## 2. Checker and skill

- [x] 2.1 [after: 1.3] Fix the reference checker: unknown rows may leave run cells empty, environment needs two items with ASCII names and versions and the given build component, issue numbers, unit words, header column numbers, the table helper; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 2.1] Update plugins/live-checks/skills/live-checks/SKILL.md: the `unknown` definition and backfill rule, the environment, issue and unit formats, setup step 2 with the build component, the run checklist; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
