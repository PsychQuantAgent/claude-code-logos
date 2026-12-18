## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / a width problem does not stop the checks`, four rows); verification: they fail on the round-8 checker.
- [x] 1.2 Test for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with `(commit unknown)` now a problem); verification: it fails on the round-8 checker.
- [x] 1.3 Tests for "The result set is closed" (`spec-example: live-check-record / result values and their outcomes` unchanged), "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has two parts`, `spec-example: live-check-record / not run rows and their outcomes`) and "The plugin states what it rests on and its testable claim" (`spec-example: live-check-record / the README row and the skill state the evidence and the claim`); verification: the checklist test fails on the round-8 skill.

## 2. Checker and skill

- [x] 2.1 [after: 1.2] Fix the reference checker: no `(commit unknown)`, checks continue after a width problem for every placed column, such rows stay in the subject checks, problems are named without parsing the header text; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.3] Update plugins/live-checks/skills/live-checks/SKILL.md: remove backfill and point to #58, private-log and no-log evidence, the two-part checklist, `unknown` empty cells, publishing any generated page, the testable claim; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
